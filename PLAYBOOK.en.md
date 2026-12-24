# Playbook: Build your AI Plan B, from an empty folder to a recovery drill

## 1. What you’ll build

A verified copy of your AI work on your own drive, plus a tested way to pick up where you left off with another AI if you lose access to your account.

```mermaid
flowchart LR
  A[Claude Code and Codex on your computer] --> B[Take inventory]
  B --> C[Back up to your drive]
  C --> D[Verify the backup]
  D --> E[Simulate losing access]
  A --> F[Write the handoff: PASSAGEM.md]
  F --> G[Another AI picks up the work]
```

## 2. Before you start

- Python 3.9 or later and git. Tested on Linux with Python 3.12 on December 23, 2026.
- You’ve already used Claude Code or Codex on this machine. For Step 7, you’ll need to be signed in to a second AI tool.
- The kit is free. Step 7 uses some of your second AI tool’s plan allowance.
- Replace anything between `<` and `>` with your own path. For example, `<YOUR_DRIVE>` becomes `/media/backup`, and `<BACKUP>` becomes `/media/backup/planob-2026-12-23_212015`.
- Make sure your drive has enough free space. If you use AI all day, your conversations may take up many gigabytes. Step 3 shows the size before copying.

## 3. The final folder tree

```
plano-b-da-ia/
├── planob.py            the entire program
├── testes/teste_planob.py
├── FICHA-PLANO-B.en.md     the worksheet you fill out
├── exemplo/             the fictional store used to test the kit
└── guia/                the project page
<your drive>/
└── planob-AAAA-MM-DD_HHMMSS/
    ├── MANIFESTO.json   the SHA-256 fingerprint of each file
    ├── claude/          sessions, skills, instructions, configuration
    └── codex/           sessions, skills, instructions, configuration
```

## 4. Steps

### Step 1 · Download and test — 🧠 you
```bash
git clone https://github.com/inematds/plano-b-da-ia && cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```
Check that the last line says `OK` (all tests passed).

### Step 2 · Take inventory — ⚙️ the program
```bash
python3 planob.py raio-x
```
Look for `CLAUDE` or `CODEX` followed by a count. If you see `ATENÇÃO` (warning), some conversations are nearing the point when Claude Code will delete them.

### Step 3 · Back up — 🧠 you choose the drive, ⚙️ the program copies the files
```bash
python3 planob.py guardar <YOUR_DRIVE> --dias 90 --simular
python3 planob.py guardar <YOUR_DRIVE> --dias 90
```
Look for `Guardado: <YOUR_DRIVE>/planob-…` (saved to the path shown). If there isn’t enough space, the program stops before copying.

### Step 4 · Verify the backup — ⚙️ the program
```bash
python3 planob.py conferir <BACKUP>
```
Look for `N de N arquivos íntegros` (all N files passed the integrity check). If a file wasn’t copied, the program lists it and exits with an error.

### Step 5 · Simulate losing access — ⚙️ the program
```bash
python3 planob.py ensaio <BACKUP>
```
Look for five lines marked `[ok]` (check passed). Each `[FALTA]` (missing) is a task to add to your worksheet.

### Step 6 · Write the handoff — ⚙️ the program
```bash
python3 planob.py passar <YOUR_PROJECT>
# If the conversation is already gone from the app, use the backup:
python3 planob.py passar <YOUR_PROJECT> --copia <BACKUP>
```
Check that `<YOUR_PROJECT>/PASSAGEM.md` exists. Read it before using it, since the second AI will receive this text.

### Step 7 · Continue with another AI — 🤖 Codex or another AI tool
Open the same folder in the second AI tool and paste the following:
```
Read PASSAGEM.md and finish the remaining work. Then run the project's tests and show me the output.
```
Run the project’s tests yourself to verify the result. For the kit’s example project, run:
```bash
cd exemplo && python3 testar.py
```
The expected output is `6 de 6 conferências passaram` (all six checks passed).

### Build the program with your AI (optional) — 🤖 Claude Code or Codex
```
Create planob.py as a single file using Python 3.9+ and only the standard library. Keep it offline and don't delete anything.
Implement these commands: raio-x (count Claude Code and Codex sessions, skills, and instructions, and flag
sessions older than cleanupPeriodDays, which defaults to 30 days), guardar (create a dated backup with a
SHA-256 MANIFESTO.json, exclude login files, mask keys in settings, and stop before copying if there isn't
enough disk space), conferir, ler (convert .jsonl sessions from both AI tools to Markdown and hide keys),
passar (write PASSAGEM.md from the most recent conversation in the folder), and ensaio (report what the
backup can restore). Write tests for every rule, including "exclude login data" and "leave the user's
files untouched". First, read one real session from each AI tool to see its format.
```

## 5. Schedule and monitor backups

To back up every Monday at 9 a.m., add this line in `crontab -e`:
```
0 9 * * 1 cd <KIT_FOLDER> && python3 planob.py guardar <YOUR_DRIVE> --dias 90 >> <YOUR_DRIVE>/planob.log 2>&1
```
Check whether it ran with `tail <YOUR_DRIVE>/planob.log`. To stop scheduled backups, remove the line. Old backups accumulate, so check your drive every so often. This schedule is optional and wasn’t covered by the kit’s tests.

## 6. Troubleshooting

| What you see | What to do |
|---|---|
| `não cabe` (not enough space) | Use another drive or a smaller `--dias` value. |
| `não achei conversa com fala feita nesta pasta` (no conversation with messages found in this folder) | Point the command at the folder where you opened the AI tool. |
| Codex conversations marked `sem fala` (no messages) | Codex changed its log format in 2026. The current version reads both formats. If this happens again, open an issue. |
| `mudou` (changed) when running `conferir` | Someone edited the backup. Make a fresh copy. |

## 7. Next steps

- Add another tool by including its folder in the `casas` and `partes` functions and handling its conversation format in `conversa`.
- Fill out the [worksheet](FICHA-PLANO-B.en.md) and repeat the drill every three months.
