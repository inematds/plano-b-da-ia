# AI Plan B

[![AI Plan B: If your account gets blocked, your work can continue](guia/assets/banner-en.jpg)](https://inematds.github.io/plano-b-da-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

On December 16, 2026, a member of the Claude Code team acknowledged that legitimate accounts had been blocked alongside accounts flagged for abuse. If that happens to your account tomorrow, how much of your work will you still have? AI Plan B is a free toolkit for people who use Claude Code or Codex every day. It shows you what's at risk on your computer, saves a verified copy of your conversations, skills, and instructions, and writes a handoff so another AI can pick up where the first one left off. It requires Python 3.9 or later. Back up your project files, such as code and documents, separately.

## 📖 User guide

Full guide at **https://inematds.github.io/plano-b-da-ia/guia/en/** · Build it from scratch with **[PLAYBOOK.en.md](PLAYBOOK.en.md)** · Fill out **[FICHA-PLANO-B.en.md](FICHA-PLANO-B.en.md)**

## Ask your AI to walk you through it

```
Read the repository at https://github.com/inematds/plano-b-da-ia (README and planob.py).
Explain in plain language what it saves and what it can't access. Don't change anything yet.
Once I say yes:
1. Download the toolkit to a folder of mine and run the tests.
2. Run the scan and tell me what's at risk without showing the contents of my conversations.
3. Ask me which drive to save the backup to. Show me how much space it will take first (--simular), and only make the backup once I say yes.
4. Verify the backup, run the recovery drill, and tell me what's missing.
5. Help me fill out FICHA-PLANO-B.en.md with my second AI, where everything is stored, and what's only in the cloud.
6. Ask me which project to test, write the handoff, and show me the text so I can remove anything private.
   Then tell me how to open the same folder in my second AI and what to paste into it.
Never upload the backup to the internet or to a public repository.
```

---

## Installation

The toolkit consists of a single file, `planob.py`, and uses the Python 3.9+ standard library. It works offline and leaves your files intact without calling any AI. The second AI receives the handoff and can read files in the project folder. Check your contract first if the folder contains client data. Tested on Linux with Python 3.12 on December 23, 2026. macOS uses the same folders. macOS and Windows are untested.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Command | What it does | Does it change anything? |
|---|---|---|
| `python3 planob.py raio-x` | Counts conversations, skills, and instructions, and tells you which projects have conversations that Claude Code is set to delete | No |
| `python3 planob.py guardar <drive>` | Creates a dated backup with verification. `--dias 30` includes only recent conversations, and `--simular` only shows the backup size | Only creates the backup |
| `python3 planob.py conferir <backup>` | Compares each file against its recorded fingerprint and reports files that weren't copied | No |
| `python3 planob.py ler <backup> <output>` | Converts conversations to plain text you can open in any editor | Only creates the text output |
| `python3 planob.py passar <project>` | Writes `PASSAGEM.md` from the latest conversation for that folder. Use `--copia <backup>` to read from the backup | Creates one file |
| `python3 planob.py ensaio <backup>` | Simulates an account block and reports what you recovered and what's missing | No |

**Where it looks** — `~/.claude` (or `CLAUDE_CONFIG_DIR`), `~/.codex` (or `CODEX_HOME`), and `~/.agents/skills`.

**What it deliberately leaves out** — Login and key files (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). It copies settings files (`settings.json`, `config.toml`) with sensitive fields redacted. In JSON, that covers everything in `env` and `headers`. In TOML, it also covers fields named for keys, passwords, or tokens. If a top-level item (such as `~/.claude/skills` or `settings.json`) is a symlink, the program shows where it points and copies from there. Inside those folders, it follows a symlink that points outside only if it points to an entire skill. It skips and lists the others. **It copies conversations in full**, including any passwords you typed into them. Only your user account can open the backup folder. Store it on a drive you own, preferably an encrypted one.

**What it can't access** — Chats on the website and cloud-only projects (request an export from your account), as well as your project files (use git or your usual backup).

### The 30-day retention period

By default, Claude Code deletes conversations older than 30 days from your computer. To keep them for a year, add the following to `~/.claude/settings.json`. [Documentation](https://code.claude.com/docs/en/claude-directory)

```json
{ "cleanupPeriodDays": 365 }
```

The minimum is 1. A value of 0 causes an error.

## The process from start to finish

1. 🧠 **You** run the scan with `python3 planob.py raio-x`.
2. 🧠 **You** choose the drive and ⚙️ the program makes the backup with `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verify the backup with `python3 planob.py conferir <backup>`.
4. ⚙️ Run the recovery drill with `python3 planob.py ensaio <backup>`.
5. ⚙️ Write the handoff with `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Another AI** picks up the work. Open the same folder in that AI and ask, "Read PASSAGEM.md and finish the work."

Steps 1 through 5 run without AI. Step 6 counts toward your usage limit on the second AI's plan.

## What we measured

On December 23, 2026, we ran a test with a fictional store. Claude Code built half of a checkout program and stopped. The toolkit wrote the handoff, and Codex, from a different company, finished the job. All six checks written beforehand passed, and the test file stayed intact. This was a single run on a small task. On that machine, Codex also read the owner's general instructions. The files are in [`exemplo/`](exemplo/).

To test readability, we randomly sampled 120 Claude Code conversations and 120 Codex conversations from a computer in daily use. They ranged from 2 KB to 3 MB, and we ran them through the `conversa` function. Of those, 231 contained readable messages. The other 9 contained only subagent activity. The conversations are private and are excluded from the repository. All 25 automated tests passed.

## If your account is already blocked

Sign in and file an appeal. Anthropic asks you **not to create another account**, because accounts created to get around a block are also blocked. You can export your data from the same screen, subject to possible restrictions based on the reason for the block. The toolkit helps you recover local work while the account block stays in effect. [Official support page](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals)

Keep your Claude subscription sign-in within Claude Code and Anthropic's apps. For third-party apps, use an API key. [Terms](https://code.claude.com/docs/en/legal-and-compliance)

## Works well with

- Prepare instructions and skills for both AIs. [agente-claude-codex](https://github.com/inematds/agente-claude-codex)
- Install an open-source agent tool. [opencode-distri](https://github.com/inematds/opencode-distri)
- Run agents on your own computer. [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot)
- Apply the same idea to GitHub. [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos)

A free educational project from [INEMA.CLUB](https://inema.club). See `LICENSE` for the license.
