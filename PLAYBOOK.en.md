# Playbook: Build your AI Plan B, from an empty folder to a dry run

## 1. What you’ll build

A verified copy of your AI work on a drive you own, and a tested way for another AI to pick up where you left off if you lose access to your account.

```mermaid
flowchart LR
  A[Claude Code and Codex on your computer] --> B[Take inventory]
  B --> C[Back up to your drive]
  C --> D[Verify the backup]
  D --> E[Rehearse losing access]
  A --> F[Write the handoff: PASSAGEM.md]
  F --> G[Another AI picks up the work]
```

## 2. Before you start

- Python 3.9 or later and git. Tested on Linux with Python 3.12 on December 23, 2026.
- You’ll need to have used Claude Code or Codex on this machine. For step 7, you’ll need to be signed in to a second AI.
- The kit is free. Step 7 uses some of your second AI plan’s quota.
- A drive with enough free space. If you use AI all day, your conversations can add up to several gigabytes. Step 3 shows the size before copying.

## 3. The final directory tree

```
plano-b-da-ia/
├── planob.py            the entire program
├── testes/teste_planob.py
├── FICHA-PLANO-B.md     the worksheet you fill out
├── exemplo/             the fictional store used in the test
└── guia/                the project page
<seu disco>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   the SHA-256 fingerprint of each file
    ├── claude/          sessoes, skills, instrucoes, config
    └── codex/           sessoes, skills, instrucoes, config
```

## 4. Steps

### Step 1 · Download and test — 🧠 you
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Check that the last line says `OK`.

### Step 2 · Take inventory — ⚙️ the program
```bash
python3 planob.py raio-x
```
Look for `CLAUDE` or `CODEX` with the counts. If you see `ATENÇÃO` (warning), some conversations are approaching the age at which Claude Code deletes them.

### Step 3 · Back up — 🧠 you choose the drive, ⚙️ the program copies the files
```bash
python3 planob.py guardar <SEU_DISCO> --dias 90 --simular
python3 planob.py guardar <SEU_DISCO> --dias 90
```
Look for `Guardado: <SEU_DISCO>/planob-…` (saved to the path shown). If there isn’t enough space, the program stops before copying.

### Step 4 · Verify the backup — ⚙️ the program
```bash
python3 planob.py conferir <CÓPIA>
```
Look for `N de N arquivos íntegros` (all N files passed the integrity check).

### Step 5 · Rehearse losing access — ⚙️ the program
```bash
python3 planob.py ensaio <CÓPIA>
```
Look for five `[ok]` lines (one per successful check). Each `[FALTA]` (missing item) is a task to add to your worksheet.

### Step 6 · Write the handoff — ⚙️ the program
```bash
python3 planob.py passar <SEU_PROJETO>
```
Check that `<SEU_PROJETO>/PASSAGEM.md` exists. Read it before you use it.

### Step 7 · Continue with another AI — 🤖 Codex or another AI
Open the same folder in the second AI and paste this:
```
Read PASSAGEM.md and finish the work. Then run the project’s tests and show me the output.
```
Run the project’s tests yourself to verify the result. For the kit’s example, run:
```bash
cd exemplo && python3 testar.py
```
Expect `6 de 6 conferências passaram` (all six checks passed).

### Build the program with your AI (optional) — 🤖 Claude Code or Codex
```
Create planob.py as a single file for Python 3.9+, using only the standard library.
Keep it offline and do not delete anything.
Commands: raio-x (counts Claude Code and Codex sessions, skills, and instructions, and
flags sessions older than cleanupPeriodDays, which defaults to 30 days), guardar (creates
a dated backup with SHA-256 hashes in MANIFESTO.json, excludes login files, masks keys
in settings, and stops before copying if there is too little disk space), conferir,
ler (converts both AIs’ .jsonl sessions to Markdown with keys hidden), passar (writes
PASSAGEM.md from the most recent conversation in the folder), and ensaio (reports what
the backup can restore). Write tests for every rule, including “excludes login data”
and “leaves the user’s files untouched.” First, read one real session from each AI
to see its format.
```

## 5. Schedule and monitor backups

To back up every Monday at 9 a.m., add this line in `crontab -e`:
```
0 9 * * 1 cd <PASTA_DO_KIT> && python3 planob.py guardar <SEU_DISCO> --dias 90 >> <SEU_DISCO>/planob.log 2>&1
```
Check whether it ran with `tail <SEU_DISCO>/planob.log`. To stop scheduled backups, remove the line. The kit keeps old backups, so check your drive from time to time. The schedule is optional and was outside the scope of the kit’s tests.

## 6. When something goes wrong

| What you see | What to do |
|---|---|
| `não cabe` (not enough space) | Use another drive or a smaller `--dias` value. |
| `não achei conversa com fala feita nesta pasta` (no conversation with messages found in this folder) | Run the command with the folder you opened in the AI. |
| Codex conversations marked `sem fala` (no messages) | Codex changed its log format in 2026. Version 1.0.0 reads both formats. If this happens again, open an issue. |
| `mudou` (changed) during verification | Someone edited the backup. Make a fresh copy. |

## 7. Next steps

- To add another tool, include its folder in the `casas` and `partes` functions and handle its session format in `conversa`.
- Fill out the [worksheet](FICHA-PLANO-B.en.md) and repeat the rehearsal every three months.
