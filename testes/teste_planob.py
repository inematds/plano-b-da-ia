import contextlib, io, json, os, sys, tempfile, time, unittest
from pathlib import Path
from unittest import mock
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
import planob

FALSA = "sk-" + "a1B2" * 8


class Base(unittest.TestCase):
    def setUp(self):
        self.t = tempfile.TemporaryDirectory(); self.addCleanup(self.t.cleanup)
        self.h = Path(self.t.name) / "casa"; self.proj = Path(self.t.name) / "loja"; self.proj.mkdir()
        c, x = self.h / ".claude", self.h / ".codex"
        (c / "projects/loja").mkdir(parents=True); (c / "skills/orcamento").mkdir(parents=True); (x / "sessions/2026/12/01").mkdir(parents=True)
        (c / "skills/orcamento/SKILL.md").write_text("orçar"); (c / "CLAUDE.md").write_text("regras")
        (c / ".credentials.json").write_text("login"); (c / "skills/orcamento/.env").write_text("X=1"); (x / "auth.json").write_text("login")
        (c / "skills/orcamento/token.json").write_text("{}"); (c / "skills/orcamento/tokenizar.md").write_text("fica")
        self.s = c / "projects/loja/s1.jsonl"
        L = [{"type": "user", "cwd": str(self.proj), "message": {"role": "user", "content": f"Crie o caixa. chave {FALSA}"}},
             {"type": "assistant", "cwd": str(self.proj), "message": {"role": "assistant", "content": [
                 {"type": "text", "text": "Fiz o total; falta o desconto."},
                 {"type": "tool_use", "name": "Write", "input": {"file_path": str(self.proj / "caixa.py")}}]}},
             {"type": "user", "isMeta": True, "message": {"content": "INTERNO"}}]
        self.s.write_text("\n".join(json.dumps(l) for l in L) + "\nlinha quebrada{")
        self.x = x / "sessions/2026/12/01/r.jsonl"
        self.x.write_text("\n".join(json.dumps(l) for l in [
            {"type": "session_meta", "payload": {"cwd": "/outra"}},
            {"type": "response_item", "payload": {"type": "message", "role": "developer", "content": "INTERNO"}},
            {"type": "event_msg", "payload": {"type": "user_message", "message": "oi codex"}},
            {"type": "event_msg", "payload": {"type": "agent_message", "message": "olá"}}]))
        amb = {k: v for k, v in os.environ.items() if k not in ("CLAUDE_CONFIG_DIR", "CODEX_HOME")}
        p = mock.patch.dict(os.environ, {**amb, "HOME": str(self.h)}, clear=True); p.start(); self.addCleanup(p.stop)

    def roda(self, *a):
        o = io.StringIO()
        with contextlib.redirect_stdout(o):
            r = planob.main([str(x) for x in a])
        return r, o.getvalue()

    def copia(self):
        d = Path(self.t.name) / "disco"; r, o = self.roda("guardar", d); self.assertEqual(r, 0, o)
        return next(d.glob("planob-*"))


class Testes(Base):
    def test_raiox_conta_e_avisa_do_prazo(self):
        velho = time.time() - 25 * 86400; os.utime(self.s, (velho, velho))
        r = planob.raiox()["ferramentas"]["claude"]
        self.assertEqual(r["partes"]["sessoes"]["arquivos"], 1)
        self.assertEqual(r["retencao"], {"dias": 30, "origem": "padrão do Claude Code", "somem_em_7_dias": 1, "projetos": ["loja"]})

    def test_raiox_respeita_ajuste_e_ignora_zero(self):
        s = self.h / ".claude/settings.json"
        s.write_text('{"cleanupPeriodDays": 365}'); self.assertEqual(planob.retencao(s.parent)[0], 365)
        s.write_text('{"cleanupPeriodDays": 0}'); self.assertEqual(planob.retencao(s.parent)[0], 30)
        s.write_text('quebrado'); self.assertEqual(planob.retencao(s.parent)[0], 30)

    def test_raiox_sem_ferramenta(self):
        with mock.patch.dict(os.environ, {"HOME": self.t.name}):
            r, o = self.roda("raio-x")
        self.assertEqual(r, 1); self.assertIn("nuvem", o)

    def test_guardar_nao_leva_login(self):
        nomes = {p.name for p in self.copia().rglob("*")}
        for n in (".credentials.json", ".env", "auth.json", "token.json"):
            self.assertNotIn(n, nomes)
        self.assertTrue({"SKILL.md", "CLAUDE.md", "s1.jsonl", "r.jsonl", "tokenizar.md"} <= nomes)

    def test_copia_so_o_dono_abre(self):
        self.assertEqual(self.copia().stat().st_mode & 0o077, 0)

    def test_guardar_recusa_destino_dentro_da_ferramenta(self):
        self.assertEqual(self.roda("guardar", self.h / ".claude/bk")[0], 2)

    def test_ajustes_vao_sem_chave(self):
        (self.h / ".codex/config.toml").write_text(f'model = "x"\nMINHA_API_KEY = "{FALSA}"\nBOT_TOKEN = "abcdefgh1234"')
        t = (self.copia() / "codex/config/config.toml").read_text()
        self.assertIn('model = "x"', t); self.assertNotIn(FALSA, t); self.assertNotIn("abcdefgh1234", t)

    def test_chave_dentro_de_json(self):
        (self.h / ".claude/settings.json").write_text(json.dumps({"model": "x", "env": {"QUALQUER": "valor-ficticio-1"},
            "mcp": {"h": {"headers": {"X-Id": "valor-ficticio-2"}, "apiKey": "valor-ficticio-3"}}}))
        t = (self.copia() / "claude/config/settings.json").read_text()
        self.assertIn('"model": "x"', t); self.assertNotIn("valor-ficticio", t)
        self.assertNotIn("valor-ficticio-4", planob.mascara('{"env":{"API_KEY":"valor-ficticio-4"}}'))

    def test_toml_por_campo(self):
        (self.h / ".codex/config.toml").write_text('''model = "x"
api_key = "abc12"
password = "minha senha longa"
segredo_token = """
linha1
"""
lista_keys = [
 "zzz1",
]
[mcp_servers.a]
command = "npx"
env = { QUALQUER = "yyy2" }
[mcp_servers.b.env]
OUTRA = "www3"
[projects."/loja"]
trust_level = "trusted"
[outros]
provider = { api_key = "abc13", password = "outra senha longa" }
lista = [
  { nome = "a", token = "vvv4" },
]
''')
        try:
            import tomllib
            tomllib.loads((self.h / ".codex/config.toml").read_text())   # o exemplo é TOML válido
        except ImportError:
            pass
        t = (self.copia() / "codex/config/config.toml").read_text()
        for x in ("abc12", "minha senha", "linha1", "zzz1", "yyy2", "www3", "abc13", "outra senha", "vvv4"):
            self.assertNotIn(x, t)
        for x in ('model = "x"', 'command = "npx"', 'trust_level = "trusted"'):
            self.assertIn(x, t)

    def test_raiz_que_e_atalho_e_seguida_com_aviso(self):
        f = Path(self.t.name) / "outra-conta"; f.mkdir(); (f / "x.json").write_text('{"env": {"A": "valor-ficticio"}}')
        k = f / "orca"; k.mkdir(); (k / "SKILL.md").write_text("oi")
        (self.h / ".claude/settings.json").symlink_to(f / "x.json"); (self.h / ".codex/skills").symlink_to(f)
        r, o = self.roda("guardar", Path(self.t.name) / "d", "--simular")
        self.assertIn("SERÃO copiados do destino", o); self.assertIn("outra-conta", o)
        c = self.copia(); self.assertTrue((c / "codex/skills/orca/SKILL.md").is_file())
        self.assertNotIn("valor-ficticio", (c / "claude/config/settings.json").read_text())

    def test_atalho_para_fora_nao_entra(self):
        f = Path(self.t.name) / "privado"; f.mkdir(); (f / "diario.txt").write_text("PRIVADO"); (f / "auth.json").write_text("PRIVADO")
        k = self.h / ".claude/skills/orcamento"
        (k / "nota.md").symlink_to(f / "diario.txt"); (k / "pasta").symlink_to(f); (self.h / ".claude/skills/solta").symlink_to(f)
        c = self.copia(); self.assertFalse([p for p in c.rglob("*") if p.is_file() and "PRIVADO" in p.read_text()])

    def test_falha_de_copia_reprova_a_conferencia(self):
        c = self.copia(); m = json.loads((c / "MANIFESTO.json").read_text()); m["falhas"] = ["/x: sem permissão"]
        (c / "MANIFESTO.json").write_text(json.dumps(m))
        r, o = self.roda("conferir", c); self.assertEqual(r, 1); self.assertIn("não foi copiado", o)
        self.assertEqual(self.roda("ensaio", c)[0], 1)

    def test_passar_pela_copia_quando_a_original_sumiu(self):
        c = self.copia(); self.s.unlink()
        self.assertEqual(self.roda("passar", self.proj)[0], 1)
        self.assertEqual(self.roda("passar", self.proj, "--copia", c)[0], 0)
        self.assertIn("falta o desconto", (self.proj / "PASSAGEM.md").read_text())

    def test_sem_espaco_nao_copia(self):
        d = Path(self.t.name) / "cheio"
        with mock.patch.object(planob.shutil, "disk_usage", lambda p: mock.Mock(free=1)):
            r, o = self.roda("guardar", d)
        self.assertEqual(r, 2); self.assertIn("não cabe", o); self.assertEqual(list(d.iterdir()), [])

    def test_dias_e_simular(self):
        velho = time.time() - 60 * 86400; os.utime(self.s, (velho, velho)); d = Path(self.t.name) / "d"
        self.assertEqual(self.roda("guardar", d, "--simular")[0], 0); self.assertEqual(list(d.iterdir()), [])
        r, o = self.roda("guardar", d, "--dias", 30); self.assertIn("1 conversa(s) com mais de 30", o)
        n = {p.name for p in d.rglob("*")}; self.assertNotIn("s1.jsonl", n); self.assertTrue({"r.jsonl", "SKILL.md"} <= n)

    def test_skill_atalho_e_laco(self):
        fora = Path(self.t.name) / "fora"; fora.mkdir(); (fora / "SKILL.md").write_text("x"); (fora / "volta").symlink_to(fora)
        (self.h / ".claude/skills/atalho").symlink_to(fora)
        self.assertTrue((self.copia() / "claude/skills/atalho/SKILL.md").is_file())

    def test_conferir_pega_mudanca_e_sumico(self):
        c = self.copia(); self.assertEqual(self.roda("conferir", c)[0], 0)
        (c / "claude/instrucoes/CLAUDE.md").write_text("outro"); (c / "claude/skills/orcamento/SKILL.md").unlink()
        r, o = self.roda("conferir", c); self.assertEqual(r, 1); self.assertIn("mudou", o); self.assertIn("sumiu", o)

    def test_conferir_pasta_qualquer(self):
        self.assertEqual(self.roda("conferir", self.proj)[0], 2)

    def test_ler_as_duas_ias_e_oculta_chave(self):
        d = Path(self.t.name) / "txt"; r, o = self.roda("ler", self.copia(), d); self.assertEqual(r, 0)
        t = "\n".join(p.read_text() for p in d.rglob("*.md"))
        self.assertIn("falta o desconto", t); self.assertIn("oi codex", t)
        self.assertNotIn(FALSA, t); self.assertNotIn("INTERNO", t)

    def test_codex_formato_novo_e_reserva(self):
        ev = lambda t, x: {"type": "event_msg", "payload": {"type": "item_completed", "item": {"type": t, "content": [{"type": x, "text": t + "!"}]}}}
        crua = lambda q, t: {"type": "response_item", "payload": {"type": "message", "role": q, "content": [{"type": "input_text", "text": t}]}}
        L = [crua("developer", "INTERNO"), crua("user", "<permissions>x"), crua("user", "faz"), ev("UserMessage", "text"), ev("AgentMessage", "Text")]
        self.x.write_text("\n".join(map(json.dumps, L)))
        self.assertEqual(planob.conversa(self.x)["falas"], [("Você", "UserMessage!"), ("IA", "AgentMessage!")])
        self.x.write_text("\n".join(map(json.dumps, L[:3])))
        self.assertEqual(planob.conversa(self.x)["falas"], [("Você", "faz")])

    def test_mascara_atribuicao(self):
        self.assertNotIn("segredo123", planob.mascara("MINHA_API_KEY=segredo123"))

    def test_passar_escreve_e_nao_sobrescreve(self):
        self.assertEqual(self.roda("passar", self.proj)[0], 0)
        t = (self.proj / "PASSAGEM.md").read_text()
        for x in ("Crie o caixa", "falta o desconto", "`caixa.py`"):
            self.assertIn(x, t)
        self.assertNotIn(FALSA, t); self.assertEqual(self.roda("passar", self.proj)[0], 2)

    def test_passar_sem_conversa(self):
        v = Path(self.t.name) / "vazio"; v.mkdir(); self.assertEqual(self.roda("passar", v)[0], 1)

    def test_ensaio(self):
        c = self.copia()
        with mock.patch.object(planob.shutil, "which", lambda n: n in ("claude", "codex")):
            r, o = self.roda("ensaio", c); self.assertEqual(r, 0, o)
        with mock.patch.object(planob.shutil, "which", lambda n: n == "claude"):
            r, o = self.roda("ensaio", c); self.assertEqual(r, 1); self.assertIn("[FALTA] outra IA", o)

    def test_nada_do_usuario_muda(self):
        foto = lambda: {str(p): (p.stat().st_mtime_ns, p.read_bytes()) for p in self.h.rglob("*") if p.is_file()}
        a = foto(); self.roda("raio-x"); c = self.copia(); self.roda("ensaio", c); self.assertEqual(a, foto())


if __name__ == "__main__":
    unittest.main()
