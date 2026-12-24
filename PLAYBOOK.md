# Playbook: monte o seu Plano B da IA, da pasta vazia ao ensaio

## 1. O que você vai construir

Uma cópia conferida do seu trabalho com IA, em disco seu, e um caminho testado para outra IA continuar se a sua conta parar.

```mermaid
flowchart LR
  A[Claude Code e Codex no seu computador] --> B[raio-x]
  B --> C[guardar no seu disco]
  C --> D[conferir]
  D --> E[ensaio do bloqueio]
  A --> F[passar: PASSAGEM.md]
  F --> G[outra IA continua]
```

## 2. Antes de começar

- Python 3.9 ou mais novo e git. Testado em Linux, Python 3.12, em 23/12/2026.
- Claude Code ou Codex já usados nesta máquina. Para o passo 7, uma segunda IA com login feito.
- Custo do kit: zero. O passo 7 gasta a cota do plano da segunda IA.
- O que está entre `<` e `>` você troca pelo seu caminho. Exemplo: `<SEU_DISCO>` vira `/media/backup`, `<CÓPIA>` vira `/media/backup/planob-2026-12-23_212015`.
- Um disco com espaço. Quem usa IA o dia todo pode ter muitos GB de conversas; o passo 3 mostra o tamanho antes.

## 3. A árvore final

```
plano-b-da-ia/
├── planob.py            o programa inteiro
├── testes/teste_planob.py
├── FICHA-PLANO-B.md     o que você preenche
├── exemplo/             a loja fictícia usada na prova
└── guia/                a página do projeto
<seu disco>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   a impressão digital (SHA-256) de cada arquivo
    ├── claude/          sessoes, skills, instrucoes, config
    └── codex/           sessoes, skills, instrucoes, config
```

## 4. Passos

### Passo 1 · Baixar e testar — 🧠 você
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Conferência: a última linha diz `OK`.

### Passo 2 · Raio-x — ⚙️ programa
```bash
python3 planob.py raio-x
```
Conferência: aparece `CLAUDE` ou `CODEX` com a contagem. Se aparecer `ATENÇÃO`, há conversas perto do prazo em que o Claude Code apaga.

### Passo 3 · Copiar — 🧠 você escolhe o disco, ⚙️ o programa copia
```bash
python3 planob.py guardar <SEU_DISCO> --dias 90 --simular
python3 planob.py guardar <SEU_DISCO> --dias 90
```
Conferência: `Guardado: <SEU_DISCO>/planob-…`. Se não couber, ele para antes de copiar.

### Passo 4 · Conferir — ⚙️ programa
```bash
python3 planob.py conferir <CÓPIA>
```
Conferência: `N de N arquivos íntegros`. Se algum arquivo não foi copiado, ele aparece na lista e o comando sai com erro.

### Passo 5 · Ensaiar o bloqueio — ⚙️ programa
```bash
python3 planob.py ensaio <CÓPIA>
```
Conferência: cinco linhas `[ok]`. Cada `[FALTA]` é uma tarefa para a sua ficha.

### Passo 6 · Escrever a passagem — ⚙️ programa
```bash
python3 planob.py passar <SEU_PROJETO>
# se a conversa já sumiu do app, use a cópia:
python3 planob.py passar <SEU_PROJETO> --copia <CÓPIA>
```
Conferência: existe `<SEU_PROJETO>/PASSAGEM.md`. Leia antes de usar: a segunda IA vai receber esse texto.

### Passo 7 · Continuar em outra IA — 🤖 Codex, ou outra
Abra a mesma pasta na segunda IA e cole:
```
Leia PASSAGEM.md e continue o trabalho até o fim. Depois rode os testes do projeto e mostre a saída.
```
Conferência: rode você mesmo os testes do projeto. No exemplo do kit:
```bash
cd exemplo && python3 testar.py
```
Saída esperada: `6 de 6 conferências passaram`.

### Construir o programa com a sua IA (opcional) — 🤖 Claude Code ou Codex
```
Crie planob.py, um arquivo só, Python 3.9+, só biblioteca padrão, sem internet e sem apagar nada.
Comandos: raio-x (conta sessões, skills e instruções do Claude Code e do Codex e avisa quais sessões
passam do prazo cleanupPeriodDays, padrão 30 dias), guardar (cópia com data, MANIFESTO.json com SHA-256,
sem arquivos de login, ajustes com chaves mascaradas, para antes se não couber no disco), conferir,
ler (sessões .jsonl das duas IAs viram Markdown, com chaves ocultas), passar (PASSAGEM.md da última
conversa da pasta) e ensaio (diz o que a cópia devolve). Escreva testes para cada regra, inclusive
"não leva login" e "não muda nada do usuário". Antes, leia uma sessão real de cada IA para ver o formato.
```

## 5. Agendar e acompanhar

Cópia toda segunda às 9 h, no `crontab -e`:
```
0 9 * * 1 cd <PASTA_DO_KIT> && python3 planob.py guardar <SEU_DISCO> --dias 90 >> <SEU_DISCO>/planob.log 2>&1
```
Veja se rodou com `tail <SEU_DISCO>/planob.log`. Para parar, apague a linha. O kit não apaga cópias antigas: revise o disco de vez em quando. O agendamento é uma sugestão e não foi exercitado nos testes do kit.

## 6. Quando der errado

| O que aparece | O que fazer |
|---|---|
| `não cabe` | outro disco ou um `--dias` menor |
| `não achei conversa com fala feita nesta pasta` | rode apontando para a pasta em que a IA foi aberta |
| conversas do Codex `sem fala` | o Codex mudou o formato dos registros em 2026; a versão atual lê os dois. Se voltar a acontecer, abra uma issue |
| `mudou` no conferir | alguém editou a cópia: faça outra |

## 7. Próximos passos

- Acrescentar outra ferramenta: inclua a pasta dela nas funções `casas` e `partes` e o formato em `conversa`.
- Preencher a [ficha](FICHA-PLANO-B.md) e repetir o ensaio a cada três meses.
