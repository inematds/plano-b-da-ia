# Playbook: Build your AI Plan B, from an empty folder to a practice run

## 1. What you’ll build

A verified backup of your AI work on your own drive, plus a tested way for another AI to pick up where you left off if you lose access to your account.

```mermaid
flowchart LR
  A[Claude Code and Codex on your computer] --> B[scan]
  B --> C[back up to your drive]
  C --> D[verify]
  D --> E[simulate losing access]
  A --> F[write the handoff: PASSAGEM.md]
  F --> G[another AI picks up the work]
```

## 2. Before you start

- Python 3.9 or later and git. Tested on Linux with Python 3.12 on December 23, 2026.
- Claude Code or Codex that you’ve already used on this machine. For step 7, you’ll also need to be signed in to a second AI tool.
- The kit is free. Step 7 uses some of the quota for your second AI tool.
- Replace anything between `<` and `>` with your own path. For example, `<YOUR_DRIVE>` becomes `/media/backup`, and `<BACKUP>` becomes `/media/backup/planob-2026-12-23_212015`.
- A drive with enough free space. If you use AI all day, your conversations can take up several gigabytes. Step 3 shows how much space you’ll need before copying.

## 3. The final folder tree

```
plano-b-da-ia/
├── planob.py            the entire program
├── testes/teste_planob.py
├── FICHA-PLANO-B.en.md     the worksheet you fill out
├── exemplo/             the fictional store used in the test
└── guia/                the project page
<your drive>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   the SHA-256 fingerprint of each file
    ├── claude/          sessions, skills, instructions
    └── codex/           sessions, skills, instructions
```

## 4. Steps

### Step 1 · Download and test — 🧠 you
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Check that the last line says `OK` (all tests passed).

### Step 2 · Scan — ⚙️ the program
```bash
python3 planob.py raio-x
```
Check that `CLAUDE` or `CODEX` appears with the counts. If you see `ATENÇÃO` (warning), some conversations are nearing the point when Claude Code will delete them.

### Step 3 · Back up — 🧠 you choose the drive, ⚙️ the program copies the files
```bash
python3 planob.py guardar <YOUR_DRIVE> --dias 90 --simular
python3 planob.py guardar <YOUR_DRIVE> --dias 90
```
Look for `Guardado: <YOUR_DRIVE>/planob-…` (saved to the path shown). If there isn’t enough space, the program stops before copying.

### Step 4 · Verify — ⚙️ the program
```bash
python3 planob.py conferir <BACKUP>
```
Look for `N de N arquivos íntegros` (N out of N files passed the integrity check). If any file is missing from the backup, the command lists it and exits with an error.

### Step 5 · Simulate losing access — ⚙️ the program
```bash
python3 planob.py ensaio <BACKUP>
```
Look for five `[ok]` lines (one for each check that passed). Each `[FALTA]` (missing) is an item to add to your worksheet.

### Step 6 · Write the handoff — ⚙️ the program
```bash
python3 planob.py passar <YOUR_PROJECT>
# If the conversation is already gone from the app, use the backup:
python3 planob.py passar <YOUR_PROJECT> --copia <BACKUP>
```
Check that `<YOUR_PROJECT>/PASSAGEM.md` exists. Read it before you use it, since the second AI will receive that text.

### Step 7 · Continue with another AI — 🤖 Codex or another AI
Open the same folder in the second AI tool and paste this:
```
Read PASSAGEM.md and finish the work. Then run the project’s tests and show me the output.
```
Run the project’s tests yourself to verify the result. For the example included in the kit:
```bash
cd exemplo && python3 testar.py
```
The expected output is `6 de 6 conferências passaram` (all six checks passed).

### Build the program with your AI (optional) — 🤖 Claude Code or Codex
```
Create planob.py as a single file. Use Python 3.9+ and only the standard library. Work offline and don’t delete anything.
Implement these commands: raio-x (counts Claude Code and Codex sessions, skills, and instructions and flags sessions
older than cleanupPeriodDays, which defaults to 30 days), guardar (creates a dated backup with SHA-256 hashes in MANIFESTO.json,
excludes login and settings files, and stops before copying if there isn’t enough disk space), conferir,
ler (converts both AI tools’ .jsonl sessions to Markdown and redacts keys), passar (creates PASSAGEM.md from the most recent
conversation in the folder), and ensaio (reports what the backup can restore). Write tests for each rule, including
“excludes login data” and “leaves the user’s files untouched.” First, read one real session from each AI tool to see its format.
```

## 5. Schedule and monitor backups

To back up every Monday at 9 a.m., add this line in `crontab -e`:
```
0 9 * * 1 cd <KIT_FOLDER> && python3 planob.py guardar <YOUR_DRIVE> --dias 90 >> <YOUR_DRIVE>/planob.log 2>&1
```
Check whether the backup ran with `tail <YOUR_DRIVE>/planob.log`. To stop scheduled backups, delete the line. The kit keeps old backups, so check the drive from time to time. Scheduling is optional and wasn’t covered by the kit’s tests.

## 6. Troubleshooting

| What you see | What to do |
|---|---|
| `não cabe` (not enough space) | Use a different drive or a smaller `--dias` value |
| `não achei conversa com fala feita nesta pasta` (no conversation with messages was found in this folder) | Run the command with the folder where you opened the AI tool |
| Codex conversations marked `sem fala` (no messages) | Codex changed its log format in 2026. The current version reads both formats. If this happens again, open an issue |
| `mudou` (changed) when running `conferir` | Someone edited the backup. Make a new one |

## 7. Next steps

- To add another tool, include its folder in the `casas` and `partes` functions and support its format in `conversa`.
- Fill out the [worksheet](FICHA-PLANO-B.en.md) and repeat the practice run every three months.
