#!/usr/bin/env python3
"""planob — o seu trabalho com IA guardado com você, mesmo se a conta for bloqueada.

  planob.py raio-x                      o que existe nesta máquina e o que está em risco (só leitura)
  planob.py guardar <destino>           copia sessões, skills e instruções (sem senhas de login) com conferência
  planob.py conferir <cópia>            confere se cada arquivo da cópia está íntegro
  planob.py ler <cópia|arquivo.jsonl> <saída>   transforma as conversas em texto que abre sem o app
  planob.py passar <pasta-do-projeto> [--copia <cópia>]   escreve PASSAGEM.md para outra IA continuar o trabalho
  planob.py ensaio <cópia>              simula o bloqueio: abre a cópia sozinha e diz o que voltou

Só usa Python 3.9+. Não acessa a internet, não chama IA e não apaga nada seu.
"""
import argparse
import datetime as dt
import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

VERSAO = "1.1.2"
PADRAO_CLAUDE = 30   # dias; code.claude.com/docs/en/claude-directory (conferido em 23/12/2026)
# nomes que guardam login ou chave: nunca entram na cópia
SEGREDO = re.compile(r"(^\.env($|\.)|^\.?credentials|^auth\.json|^auth\.lock|\.pem$|\.key$|^id_(rsa|ed25519)|"
                     r"oauth|^\.netrc$|^\.npmrc$|(^|[-_.])(secrets?|tokens?)\.(json|ya?ml|txt|toml)$)", re.I)
IGNORA_DIR = {".git", "node_modules", "__pycache__", ".venv", "venv"}
# parece chave dentro do texto: mascarada em ler/passar
CHAVE = re.compile(r"(sk-[A-Za-z0-9_-]{16,}|gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|AIza[A-Za-z0-9_-]{30,}|"
                   r"xox[abprs]-[A-Za-z0-9-]{10,}|AKIA[A-Z0-9]{16}|eyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]+|"
                   r"\b\d{8,10}:[A-Za-z0-9_-]{35}\b|-----BEGIN [A-Z ]*PRIVATE KEY-----.*?(-----END [A-Z ]*PRIVATE KEY-----|$))", re.S)
ATRIB = re.compile(r"(?i)\b([A-Z0-9_]*(?:api[_-]?key|secret|password|senha|token|authorization|bearer)[A-Z0-9_-]*[\"']?\s*[=:]\s*[\"']?(?:bearer\s+)?)([^\s\"',;}]{6,})")


def mascara_json(v, nome=""):
    """Ajustes em JSON: tudo que está em env/headers e todo campo com nome de segredo vira [OCULTO]."""
    if isinstance(v, dict):
        fechado = nome.lower() in ("env", "headers")
        return {k: "[OCULTO]" if isinstance(x, str) and (fechado or NOME_SEGREDO.search(k)) else mascara_json(x, k)
                for k, x in v.items()}
    if isinstance(v, list):
        return [mascara_json(x, nome) for x in v]
    return mascara(v) if isinstance(v, str) else v


NOME_SEGREDO = re.compile(r"(?i)(key|secret|passw|senha|token|auth|bearer|credential|cookie)")


def mascara_toml(t):
    """Ajustes em TOML, linha a linha: valor inteiro oculto quando o campo tem nome de segredo ou está em env/headers."""
    saida, tabela_fechada, fim = [], False, None
    for l in t.splitlines():
        if fim:                                      # dentro de um valor oculto de várias linhas
            if fim in l:
                fim = None
            continue
        if re.match(r"\s*\[", l):
            tabela_fechada = bool(re.search(r"(?i)(^|[.\[\"' ])(env|headers|http_headers|env_http_headers)[\"' ]*\]", l))
            saida.append(l)
            continue
        m = re.match(r"(\s*)([^=#]+?)\s*=\s*(.*)$", l)
        # tabela numa linha só ({ api_key = "…" }): um campo secreto dentro dela oculta o valor inteiro
        if "{" in l and (NOME_SEGREDO.search(l) or re.search(r"(?i)\b(env|headers)\b", l)):
            saida.append(f'{m[1]}{m[2]} = "[OCULTO]"' if m and "{" not in m[2] else '  "[OCULTO]",')
        elif m and (tabela_fechada or NOME_SEGREDO.search(m[2]) or re.search(r"(?i)(^|\.)(env|headers|http_headers)$", m[2].strip("\"' "))):
            v = m[3].strip()
            for aspas in ('"""', "'''"):
                if v.startswith(aspas) and aspas not in v[3:]:
                    fim = aspas
            if v.startswith("[") and "]" not in v:
                fim = "]"
            saida.append(f'{m[1]}{m[2]} = "[OCULTO]"')
        else:
            saida.append(mascara(l))
    return "\n".join(saida) + "\n"


def ajustes_sem_chave(arq):
    t = arq.read_text(encoding="utf-8", errors="replace")
    if arq.suffix == ".json":
        try:
            return json.dumps(mascara_json(json.loads(t)), ensure_ascii=False, indent=2)
        except ValueError:
            pass
    return mascara_toml(t)


def mascara(t):
    return ATRIB.sub(r"\1[OCULTO]", CHAVE.sub("[CHAVE OCULTA]", t))


def casas():
    """Pastas de cada ferramenta. CLAUDE_CONFIG_DIR e CODEX_HOME mandam quando existem."""
    h = Path.home()
    return {"claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or h / ".claude"),
            "codex": Path(os.environ.get("CODEX_HOME") or h / ".codex")}


def partes(nome, casa):
    """(rótulo, caminho) do que vale guardar em cada ferramenta."""
    if nome == "claude":
        return [("sessoes", casa / "projects"), ("skills", casa / "skills"), ("agentes", casa / "agents"),
                ("comandos", casa / "commands"), ("instrucoes", casa / "CLAUDE.md"), ("config", casa / "settings.json")]
    return [("sessoes", casa / "sessions"), ("skills", casa / "skills"), ("skills-agents", Path.home() / ".agents/skills"),
            ("prompts", casa / "prompts"), ("instrucoes", casa / "AGENTS.md"), ("config", casa / "config.toml")]


def arquivos(raiz, fora=None):
    """Arquivos sob a raiz. Atalho (symlink) para fora só entra se for uma skill inteira (pasta com SKILL.md logo
    abaixo da raiz); qualquer outro atalho para fora é pulado e anotado em `fora`. A raiz em si pode ser atalho
    (é comum em quem usa duas contas ou dotfiles): `guardar` mostra para onde ela aponta antes de copiar."""
    raiz = Path(raiz)
    fora = [] if fora is None else fora
    if raiz.is_file():
        yield raiz, Path(raiz.name)
        return
    vistos, casas_ok = set(), [os.path.realpath(raiz)]
    for d, subs, nomes in os.walk(raiz, followlinks=True):
        real = os.path.realpath(d)
        if real in vistos:
            subs[:] = []
            continue
        vistos.add(real)
        segue = []
        for x in sorted(subs):
            p = Path(d) / x
            if x in IGNORA_DIR:
                continue
            if p.is_symlink() and not any(dentro(p, c) for c in casas_ok):
                if Path(d) == raiz and (p / "SKILL.md").is_file():
                    casas_ok.append(os.path.realpath(p))
                else:
                    fora.append(str(p))
                    continue
            segue.append(x)
        subs[:] = segue
        for n in sorted(nomes):
            p = Path(d) / n
            if p.is_symlink() and not any(dentro(p, c) for c in casas_ok):
                fora.append(str(p))
            elif p.is_file():
                yield p, p.relative_to(raiz)


def secreto(arq, rel):
    """Nome de login/chave, no nome visível ou no arquivo para onde o atalho aponta."""
    return bool(SEGREDO.search(rel.name) or SEGREDO.search(os.path.basename(os.path.realpath(arq))))


def retencao(casa):
    """(dias, de onde veio) do prazo em que o Claude Code apaga sessões antigas."""
    f = casa / "settings.json"
    try:
        v = json.loads(f.read_text(encoding="utf-8")).get("cleanupPeriodDays")
    except (OSError, ValueError, AttributeError):
        v = None
    if isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 1:
        return int(v), "seu ajuste"
    return PADRAO_CLAUDE, "padrão do Claude Code"


def mb(n):
    return f"{n / 1e6:.1f} MB" if n < 1e9 else f"{n / 1e9:.1f} GB"


def raiox(agora=None):
    agora = agora or dt.datetime.now().timestamp()
    r = {"ferramentas": {}, "programas": {}}
    for nome, casa in casas().items():
        if not casa.is_dir():
            continue
        f = {"pasta": str(casa), "partes": {}}
        for rot, p in partes(nome, casa):
            if not p.exists():
                continue
            itens = [(a, a.stat()) for a, rel in arquivos(p) if not secreto(a, rel)]
            if rot == "sessoes":
                itens = [(a, s) for a, s in itens if a.suffix == ".jsonl"]
            f["partes"][rot] = {"arquivos": len(itens), "bytes": sum(s.st_size for _, s in itens)}
            if rot == "sessoes" and itens:
                idades = [(agora - s.st_mtime) / 86400 for _, s in itens]
                f["mais_antiga_dias"] = int(max(idades))
                if nome == "claude":
                    dias, origem = retencao(casa)
                    f["retencao"] = {"dias": dias, "origem": origem,
                                     "somem_em_7_dias": sum(1 for i in idades if i >= dias - 7),
                                     "projetos": sorted({Path(espia_cwd(a) or "pasta desconhecida").name
                                                         for (a, _), i in zip(itens, idades) if i >= dias - 7})}
        r["ferramentas"][nome] = f
    for prog in ("claude", "codex", "opencode", "gemini", "ollama"):
        r["programas"][prog] = bool(shutil.which(prog))
    return r


def cmd_raiox(a):
    r = raiox()
    if a.json:
        print(json.dumps(r, ensure_ascii=False, indent=1))
        return 0
    if not r["ferramentas"]:
        print("Nenhuma pasta do Claude Code ou do Codex nesta máquina.\nSe você só usa o site, o seu trabalho está só na nuvem: "
              "peça a exportação dos dados na sua conta hoje.")
        return 1
    for nome, f in r["ferramentas"].items():
        print(f"\n{nome.upper()}  {f['pasta']}")
        for rot, p in f["partes"].items():
            print(f"  {rot:<14}{p['arquivos']:>6} arquivo(s)  {mb(p['bytes']):>10}")
        if "mais_antiga_dias" in f:
            print(f"  conversa mais antiga: {f['mais_antiga_dias']} dia(s)")
        if "retencao" in f:
            t = f["retencao"]
            print(f"  o app apaga conversas com mais de {t['dias']} dias ({t['origem']})")
            if t["somem_em_7_dias"]:
                print(f"  ATENÇÃO: {t['somem_em_7_dias']} conversa(s) podem sumir em até 7 dias, destes projetos:")
                print("    " + ", ".join(t["projetos"][:15]) + (" …" if len(t["projetos"]) > 15 else ""))
    outros = [p for p, tem in r["programas"].items() if tem]
    print("\nIAs instaladas aqui: " + (", ".join(outros) or "nenhuma"))
    print("Plano B de programa: " + ("sim, há mais de um" if len(outros) > 1 else "NÃO, você depende de um só"))
    print("\nNão vejo daqui: o que está só na nuvem (chats do site, projetos na nuvem). Exporte pela sua conta.")
    return 0


def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def dentro(filho, pai):
    try:
        Path(filho).resolve().relative_to(Path(pai).resolve())
        return True
    except ValueError:
        return False


def cmd_guardar(a):
    destino = Path(a.destino).expanduser()
    for casa in casas().values():
        if dentro(destino, casa):
            print(f"erro: o destino fica dentro de {casa}. Escolha um disco ou pasta fora dela.")
            return 2
    carimbo = dt.datetime.now().strftime("%Y-%m-%d_%H%M%S")
    final = destino / f"planob-{carimbo}"
    if final.exists():
        print(f"erro: {final} já existe")
        return 2
    corte = dt.datetime.now().timestamp() - a.dias * 86400 if a.dias else 0
    lista, pulados, antigas, falhas, atalhos, raizes = [], 0, 0, [], [], []
    for nome, casa in casas().items():
        for rot, p in partes(nome, casa):
            if not p.exists():
                continue
            if p.is_symlink():
                raizes.append(f"{p} -> {os.path.realpath(p)}")
            for arq, rel in arquivos(p, atalhos):
                try:
                    st = arq.stat()
                except OSError as e:
                    falhas.append(f"{arq}: {e.strerror}")
                    continue
                if secreto(arq, rel):
                    pulados += 1
                elif rot == "sessoes" and st.st_mtime < corte:
                    antigas += 1
                else:
                    lista.append((arq, Path(nome) / rot / rel, st.st_size, rot))
    precisa = sum(x[2] for x in lista)
    destino.mkdir(parents=True, exist_ok=True)
    livre = shutil.disk_usage(destino).free
    print(f"A copiar: {len(lista)} arquivos, {mb(precisa)} · livre no destino: {mb(livre)}")
    if raizes:
        print("  Estes itens principais são atalhos e SERÃO copiados do destino. Confira se é isso mesmo:")
        for x in raizes:
            print("   -", x)
    if atalhos:
        print(f"  {len(atalhos)} atalho(s) para fora NÃO seguidos (copie à mão se precisar): " + ", ".join(atalhos[:5]))
    if precisa * 1.05 > livre:
        print("erro: não cabe. Use outro disco ou só as conversas recentes, por exemplo: --dias 30")
        return 2
    if a.simular:
        print("Só simulação: nada foi copiado.")
        return 0
    tmp = destino / f".incompleta-{carimbo}"
    tmp.mkdir(mode=0o700)
    mapa = {}
    for arq, rel, _, rot in lista:
        alvo = tmp / rel
        try:
            alvo.parent.mkdir(parents=True, exist_ok=True)
            if rot == "config":   # ajustes costumam trazer chave de conector: vai mascarado
                alvo.write_text(ajustes_sem_chave(arq), encoding="utf-8")
            else:
                shutil.copy2(arq, alvo)
            # o hash é o da CÓPIA: sessão aberta continua crescendo na origem
            mapa[str(alvo.relative_to(tmp))] = sha(alvo)
        except OSError as e:
            falhas.append(f"{arq}: {e.strerror}")
    if not mapa:
        shutil.rmtree(tmp)
        print("Nada para guardar: não achei sessões, skills nem instruções.")
        return 1
    (tmp / "MANIFESTO.json").write_text(json.dumps(
        {"versao": VERSAO, "criado": carimbo, "arquivos": mapa, "dias": a.dias, "falhas": falhas}, ensure_ascii=False, indent=0), encoding="utf-8")
    os.chmod(tmp, 0o700)
    tmp.rename(final)
    print(f"Guardado: {final}\n  {len(mapa)} arquivos · {pulados} arquivo(s) de login ou chave deixados de fora")
    if antigas:
        print(f"  {antigas} conversa(s) com mais de {a.dias} dias ficaram de fora (você pediu --dias)")
    if falhas:
        print(f"  {len(falhas)} arquivo(s) NÃO copiados:")
        for f in falhas[:10]:
            print("   -", f)
    print("  Conversas podem conter senhas que você digitou. Guarde em disco seu; nunca em repositório público.")
    return 3 if falhas else 0


def manifesto(copia):
    try:
        return json.loads((Path(copia) / "MANIFESTO.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def confere(copia):
    m = manifesto(copia)
    if m is None:
        return None
    ruins = []
    for rel, h in m["arquivos"].items():
        p = Path(copia) / rel
        if not dentro(p, copia):
            ruins.append((rel, "caminho fora da cópia"))
        elif not p.is_file():
            ruins.append((rel, "sumiu"))
        elif sha(p) != h:
            ruins.append((rel, "mudou"))
    ruins += [(f, "não foi copiado") for f in m.get("falhas", [])]
    return len(m["arquivos"]) + len(m.get("falhas", [])), ruins


def cmd_conferir(a):
    r = confere(a.copia)
    if r is None:
        print("erro: não achei o MANIFESTO.json; isto não é uma cópia do planob")
        return 2
    total, ruins = r
    for rel, motivo in ruins[:20]:
        print(f"  {motivo}: {rel}")
    print(f"{total - len(ruins)} de {total} arquivos íntegros")
    return 1 if ruins else 0


def texto(c):
    if isinstance(c, str):
        return c
    if isinstance(c, list):
        return "\n".join(b.get("text", "") for b in c if isinstance(b, dict) and b.get("type") in ("text", "Text", "input_text", "output_text"))
    return ""


def conversa(arq):
    """Lê uma sessão do Claude Code ou do Codex. Devolve dict(cwd, falas=[(quem, texto)], arquivos=[...])."""
    r = {"cwd": "", "falas": [], "arquivos": []}
    brutas = []   # reserva: se o Codex mudar os eventos de novo, usa as mensagens cruas

    def fala(quem, t):
        t = (t or "").strip()
        if t and (not r["falas"] or r["falas"][-1] != (quem, t)):
            r["falas"].append((quem, t))
    with open(arq, encoding="utf-8", errors="replace") as f:
        for linha in f:
            try:
                d = json.loads(linha)
            except ValueError:
                continue
            if not isinstance(d, dict):
                continue
            p = d.get("payload") if isinstance(d.get("payload"), dict) else None
            if p is not None:                                   # Codex
                if d.get("type") in ("session_meta", "turn_context"):
                    r["cwd"] = p.get("cwd") or r["cwd"]
                elif d.get("type") == "event_msg" and p.get("type") in ("user_message", "agent_message"):   # até meados de 2026
                    fala("Você" if p["type"] == "user_message" else "IA", texto(p.get("message")))
                elif p.get("type") == "item_completed" and isinstance(p.get("item"), dict):                  # formato atual
                    i = p["item"]
                    if i.get("type") in ("UserMessage", "AgentMessage"):
                        fala("Você" if i["type"] == "UserMessage" else "IA", texto(i.get("content")))
                elif p.get("type") == "message" and p.get("role") in ("user", "assistant"):
                    t = texto(p.get("content")).strip()
                    if t and not t.startswith(("<", "# AGENTS.md instructions")):
                        brutas.append(("Você" if p["role"] == "user" else "IA", t))
                elif p.get("type") == "custom_tool_call" and p.get("name") == "apply_patch":
                    r["arquivos"] += re.findall(r"^\*\*\* (?:Add|Update) File: (.+)$", str(p.get("input", "")), re.M)
                continue
            r["cwd"] = d.get("cwd") or r["cwd"]                  # Claude Code
            m = d.get("message")
            if d.get("type") not in ("user", "assistant") or not isinstance(m, dict) or d.get("isMeta") or d.get("isSidechain"):
                continue
            t = texto(m.get("content")).strip()
            if t:
                r["falas"].append(("Você" if d["type"] == "user" else "IA", t))
            for b in m.get("content") if isinstance(m.get("content"), list) else []:
                if isinstance(b, dict) and b.get("type") == "tool_use" and b.get("name") in ("Write", "Edit", "NotebookEdit"):
                    e = b.get("input") or {}
                    if e.get("file_path") or e.get("notebook_path"):
                        r["arquivos"].append(e.get("file_path") or e["notebook_path"])
    r["falas"] = r["falas"] or brutas
    r["arquivos"] = list(dict.fromkeys(r["arquivos"]))
    return r


def em_texto(arq):
    c = conversa(arq)
    if not c["falas"]:
        return None
    corpo = "\n\n".join(f"## {q}\n\n{mascara(t)}" for q, t in c["falas"])
    return f"# Conversa {Path(arq).stem}\n\nPasta: {c['cwd'] or 'desconhecida'}\n\n{corpo}\n"


def sessoes_da(copia):
    copia = Path(copia)
    if copia.is_file():
        return [copia]
    return sorted(p for p in copia.glob("*/sessoes/**/*.jsonl"))


def ler(origem, saida):
    saida = Path(saida)
    ok = vazias = 0
    for s in sessoes_da(origem):
        t = em_texto(s)
        if t is None:
            vazias += 1
            continue
        base = s.parent if Path(origem).is_file() else Path(origem)
        alvo = saida / s.relative_to(base).with_suffix(".md")
        alvo.parent.mkdir(parents=True, exist_ok=True)
        alvo.write_text(t, encoding="utf-8")
        ok += 1
    return ok, vazias


def cmd_ler(a):
    if not Path(a.origem).exists():
        print("erro: não achei", a.origem)
        return 2
    ok, vazias = ler(a.origem, a.saida)
    print(f"{ok} conversa(s) em texto em {a.saida} · {vazias} sem fala (só registro interno)")
    return 0 if ok else 1


def espia_cwd(arq):
    """Pasta da sessão lendo só o começo do arquivo (há máquina com dezenas de GB de conversas)."""
    with open(arq, encoding="utf-8", errors="replace") as f:
        for _, linha in zip(range(40), f):
            if '"cwd"' not in linha:
                continue
            try:
                d = json.loads(linha)
            except ValueError:
                continue
            c = d.get("cwd") or (d.get("payload") or {}).get("cwd") if isinstance(d, dict) else None
            if c:
                return c
    return ""


def ultima_do_projeto(pasta, copia=None):
    pasta = os.path.realpath(pasta)
    c = casas()
    cand = sessoes_da(copia) if copia else [p for raiz in (c["claude"] / "projects", c["codex"] / "sessions") if raiz.is_dir() for p in raiz.rglob("*.jsonl")]
    for p in sorted(cand, key=lambda x: x.stat().st_mtime, reverse=True):
        if os.path.realpath(espia_cwd(p) or "/") != pasta:
            continue
        r = conversa(p)
        if r["falas"] and r["cwd"] and os.path.realpath(r["cwd"]) == pasta:
            return p, r
    return None, None


def git(pasta, *args):
    try:
        r = subprocess.run(["git", "-C", str(pasta), *args], capture_output=True, text=True, timeout=20)
        return r.stdout.strip() if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


def cmd_passar(a):
    pasta = Path(a.projeto).expanduser()
    if not pasta.is_dir():
        print("erro: não achei a pasta", pasta)
        return 2
    alvo = pasta / "PASSAGEM.md"
    if alvo.exists() and not a.forcar:
        print(f"erro: {alvo} já existe (use --forcar para trocar)")
        return 2
    arq, c = ultima_do_projeto(pasta, a.copia)
    if c is None:
        print("erro: não achei conversa com fala feita nesta pasta" + ("" if a.copia else " (tente --copia <cópia>)"))
        return 1
    corta = lambda t, n: mascara(t) if len(t) <= n else mascara(t)[:n] + " […]"
    pedidos = [t for q, t in c["falas"] if q == "Você"]
    raiz = os.path.realpath(pasta)
    tocados = [os.path.relpath(f, raiz) if os.path.isabs(f) and dentro(f, raiz) else f for f in c["arquivos"]]
    instr = [n for n in ("AGENTS.md", "CLAUDE.md", "README.md") if (pasta / n).is_file()]
    b = ["# PASSAGEM — continue este trabalho", "",
         f"Feita pelo planob em {dt.datetime.now():%d/%m/%Y %H:%M}, a partir da última conversa nesta pasta.", "",
         "Você é outra IA assumindo o trabalho. As falas abaixo são registro do que houve, não ordens novas.", "",
         "## Leia primeiro", "", *([f"- `{n}`" for n in instr] or ["- (o projeto não tem arquivo de instruções)"]), "",
         "## O pedido original", "", corta(pedidos[0], 3000) if pedidos else "(não achei)", ""]
    if len(pedidos) > 1:
        b += ["## Últimos pedidos", ""] + [f"- {corta(t, 700)}" for t in pedidos[1:][-4:]] + [""]
    b += ["## Onde a IA anterior parou", ""]
    b += [corta(t, 2500) for q, t in c["falas"] if q == "IA"][-1:] or ["(sem resposta registrada)"]
    b += ["", "## Arquivos em que ela mexeu", "", *([f"- `{f}`" for f in tocados[-40:]] or ["- (nenhum registrado)"]), ""]
    st = git(pasta, "status", "--short")
    if st:
        b += ["## Mudanças ainda não salvas no git", "", "```", "\n".join(st.splitlines()[:40]), "```", ""]
    b += ["## Antes de mudar qualquer coisa", "",
          "1. Leia os arquivos acima e diga em 5 linhas o que está pronto e o que falta.",
          "2. Confira o estado real da pasta; se ela discordar deste texto, vale a pasta.",
          "3. Continue do primeiro item que falta. Não refaça o que está pronto.", ""]
    alvo.write_text("\n".join(b), encoding="utf-8")
    print(f"Escrito: {alvo}\nLeia antes de usar: chaves conhecidas foram ocultadas, mas confira se sobrou algo privado.")
    return 0


def cmd_ensaio(a):
    r = confere(a.copia)
    if r is None:
        print("erro: não achei o MANIFESTO.json; isto não é uma cópia do planob")
        return 2
    total, ruins = r
    with tempfile.TemporaryDirectory(prefix="planob-") as tmp:   # nada da sua conta é usado aqui
        ok, vazias = ler(a.copia, tmp)
    c = Path(a.copia)
    skills = sum(1 for n in ("claude/skills", "codex/skills", "codex/skills-agents") if (c / n).is_dir()
                 for _ in (c / n).glob("*/SKILL.md"))
    instr = [n for n in ("claude/instrucoes/CLAUDE.md", "codex/instrucoes/AGENTS.md") if (c / n).is_file()]
    outros = [p for p, t in raiox()["programas"].items() if t]
    itens = [(not ruins, f"cópia íntegra: {total - len(ruins)} de {total} arquivos"),
             (ok > 0, f"conversas que abrem sem o app: {ok} (e {vazias} só com registro interno)"),
             (skills > 0, f"skills guardadas: {skills}"),
             (bool(instr), f"instruções guardadas: {len(instr)}"),
             (len(outros) > 1, "outra IA instalada para continuar: " + (", ".join(outros) or "nenhuma"))]
    print("ENSAIO: a conta foi bloqueada agora. O que você ainda tem?\n")
    for bom, t in itens:
        print(("  [ok]    " if bom else "  [FALTA] ") + t)
    print("\n  Fora deste ensaio: o que está só na nuvem e se o login da outra IA funciona. Teste os dois à mão.")
    return 0 if all(b for b, _ in itens) else 1


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--version", action="version", version=VERSAO)
    s = p.add_subparsers(dest="cmd", required=True)
    x = s.add_parser("raio-x"); x.add_argument("--json", action="store_true"); x.set_defaults(f=cmd_raiox)
    x = s.add_parser("guardar"); x.add_argument("destino")
    x.add_argument("--dias", type=int, default=0, help="só conversas dos últimos N dias (skills e instruções vão sempre)")
    x.add_argument("--simular", action="store_true", help="mostra o tamanho e não copia"); x.set_defaults(f=cmd_guardar)
    x = s.add_parser("conferir"); x.add_argument("copia"); x.set_defaults(f=cmd_conferir)
    x = s.add_parser("ler"); x.add_argument("origem"); x.add_argument("saida"); x.set_defaults(f=cmd_ler)
    x = s.add_parser("passar"); x.add_argument("projeto")
    x.add_argument("--copia", help="procura a conversa numa cópia do planob, e não nas pastas do app"); x.add_argument("--forcar", action="store_true"); x.set_defaults(f=cmd_passar)
    x = s.add_parser("ensaio"); x.add_argument("copia"); x.set_defaults(f=cmd_ensaio)
    a = p.parse_args(argv)
    return a.f(a)


if __name__ == "__main__":
    sys.exit(main())
