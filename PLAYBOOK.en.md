# Playbook: build your AI Plan B, from an empty folder to a dry run

## 1. What you’ll build

A verified copy of your AI work on a drive you control, plus a tested way for another AI to pick up where you left off if you lose access to your account.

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
- Claude Code or Codex that you’ve already used on this machine. For step 7, you’ll also need to be signed in to a second AI tool.
- The kit is free. Step 7 uses some of your second AI tool’s plan allowance.
- Replace anything between `<` and `>` with your own path. For example, `<SEU_DISCO>` becomes `/media/backup`, and `<CÓPIA>` becomes `/media/backup/planob-2026-12-23_212015`.
- A drive with enough free space. If you use AI all day, your conversations may take up several gigabytes. Step 3 shows how much space you’ll need before copying.

## 3. The final directory tree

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

## 4. Steps

### Step 1 · Download and test — 🧠 you
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
The last line should say `OK` (the tests passed).

### Step 2 · Take inventory — ⚙️ the program
```bash
python3 planob.py raio-x
```
Look for `CLAUDE` or `CODEX` (the tool the counts apply to) alongside the counts. If you see `ATENÇÃO` (warning), some conversations are approaching the date when Claude Code will delete them.

### Step 3 · Back up — 🧠 you choose the drive, ⚙️ the program copies the files
```bash
python3 planob.py guardar <SEU_DISCO> --dias 90 --simular
python3 planob.py guardar <SEU_DISCO> --dias 90
```
Look for `Guardado: <SEU_DISCO>/planob-…` (the backup was saved to that path). If there isn’t enough space, the program stops before copying.

### Step 4 · Verify the backup — ⚙️ the program
```bash
python3 planob.py conferir <CÓPIA>
```
Look for `N de N arquivos íntegros` (all N files passed the integrity check). If any file was missed during copying, the program lists it and exits with an error.

### Step 5 · Rehearse losing access — ⚙️ the program
```bash
python3 planob.py ensaio <CÓPIA>
```
You should see five `[ok]` lines (five checks passed). Each `[FALTA]` (missing) is an item to add to your worksheet.

### Step 6 · Write the handoff — ⚙️ the program
```bash
python3 planob.py passar <SEU_PROJETO>
# se a conversa já sumiu do app, use a cópia:
python3 planob.py passar <SEU_PROJETO> --copia <CÓPIA>
```
Check that `<SEU_PROJETO>/PASSAGEM.md` exists. Read it before using it, since the second AI will receive that text.

### Step 7 · Continue with another AI — 🤖 Codex or another tool
Open the same folder in the second AI tool and paste the following.
```
Read PASSAGEM.md and pick up where the work left off. Carry it through to completion, then run the project’s tests and show me the output.
```
Run the project’s tests yourself to verify the result. For the example included in the kit, run the following.
```bash
cd exemplo && python3 testar.py
```
You should see `6 de 6 conferências passaram` (all six checks passed).

### Build the program with your AI (optional) — 🤖 Claude Code or Codex
```
Create planob.py as a single file for Python 3.9+. Use only the standard library, with no internet access or file deletion.
Implement these commands: raio-x (count Claude Code and Codex sessions, skills, and instructions, and flag sessions
older than cleanupPeriodDays, which defaults to 30 days), guardar (make a dated backup with SHA-256 hashes in MANIFESTO.json,
exclude login files, mask keys in settings, and stop before copying if there isn’t enough disk space), conferir,
ler (convert .jsonl sessions from both tools to Markdown and hide keys), passar (write PASSAGEM.md from the latest
conversation in the folder), and ensaio (report what the backup can recover). Write tests for every rule, including
"exclude login files" and "leave the user's files untouched". First, read one real session from each AI tool to see its format.
```

## 5. Schedule and monitor backups

To back up every Monday at 9 a.m., add this line in `crontab -e`.
```
0 9 * * 1 cd <PASTA_DO_KIT> && python3 planob.py guardar <SEU_DISCO> --dias 90 >> <SEU_DISCO>/planob.log 2>&1
```
Use `tail <SEU_DISCO>/planob.log` to see whether the backup ran. To stop the schedule, delete the line. The kit keeps old backups, so check the drive from time to time. The kit’s tests do not cover this suggested schedule.

## 6. Troubleshooting

| What you see | What to do |
|---|---|
| `não cabe` (not enough disk space) | Use another drive or a smaller `--dias` value |
| `não achei conversa com fala feita nesta pasta` (no conversation with messages found for this folder) | Run the command with the folder where you opened the AI tool |
| Codex conversations marked `sem fala` (no messages) | Codex changed its log format in 2026. The current version reads both formats. If this happens again, open an issue |
| `mudou` (changed) during verification | Someone edited the backup. Make a new one |

## 7. Next steps

- To add another tool, add its folder to the `casas` and `partes` functions and its conversation format to `conversa`.
- Fill out the [worksheet](FICHA-PLANO-B.en.md) and repeat the rehearsal every three months.
