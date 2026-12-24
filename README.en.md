# AI Plan B

[![AI Plan B: if your account gets blocked, your work can continue](guia/assets/banner-en.jpg)](https://inematds.github.io/plano-b-da-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

On December 16, 2026, a member of the Claude Code team acknowledged that legitimate accounts had been blocked alongside accounts flagged for abuse. If that happens to you tomorrow, how much of your work will you still have? AI Plan B is a free toolkit for people who use Claude Code or Codex every day. It shows you what’s at risk on your computer, creates a verified backup of your conversations, skills, and instructions, and writes a handoff so another AI can pick up where the first one left off. It requires Python 3.9 or later.

## 📖 User guide

**[Full guide](https://inematds.github.io/plano-b-da-ia/guia/en/)** · Build it from scratch with **[PLAYBOOK.md](PLAYBOOK.en.md)** · Fill out **[FICHA-PLANO-B.md](FICHA-PLANO-B.en.md)**

## Ask your AI to walk through it with you

```
Read the repository at https://github.com/inematds/plano-b-da-ia (README and planob.py).
Explain in plain language what it backs up and what it can’t access. Don’t change anything yet.
Once I say yes:
1. Download the toolkit to a folder of mine and run the tests.
2. Run the raio-x scan and tell me what’s at risk without showing the contents of my conversations.
3. Ask me which drive to save the backup to. Show me the size first (--simular) and only make the backup after I say yes.
4. Verify the backup, run the recovery drill, and tell me what was missing.
5. Help me fill out FICHA-PLANO-B.md with the backup AI, where everything is, and what’s stored only in the cloud.
Never upload the backup to the internet or to a public repository.
```

---

## Technical setup

The toolkit is a single file, `planob.py`, and uses only the Python 3.9+ standard library. It runs offline, makes no AI calls, and leaves your files intact. It was tested on Linux with Python 3.12 on December 23, 2026. macOS uses the same folders. Testing covered Linux only.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Command | What it does | Does it change anything? |
|---|---|---|
| `python3 planob.py raio-x` | Counts conversations, skills, and instructions and flags conversations Claude Code will delete | No |
| `python3 planob.py guardar <disco>` | Creates a dated backup with verification data. `--dias 30` includes only recent conversations, and `--simular` just shows the size | Only creates the backup |
| `python3 planob.py conferir <cópia>` | Checks each file against its recorded fingerprint | No |
| `python3 planob.py ler <cópia> <saída>` | Converts conversations into text you can open in any editor | Only creates the text |
| `python3 planob.py passar <projeto>` | Writes `PASSAGEM.md` based on the latest conversation for that folder | Creates one file |
| `python3 planob.py ensaio <cópia>` | Simulates an account block and reports what you recovered and what’s missing | No |

**Where it looks** — `~/.claude` (or `CLAUDE_CONFIG_DIR`), `~/.codex` (or `CODEX_HOME`), and `~/.agents/skills`.

**What it deliberately leaves out** — Login and key files (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). Settings files (`settings.json`, `config.toml`) are included with keys masked. **Conversations are backed up in full.** If you typed a password in a conversation, it’s in the backup. That’s why only your user account can open the folder. Use your own drive, preferably an encrypted one.

**What it can’t access** — Chats on the website and projects stored only in the cloud. Request an export from your account to get those.

### The 30-day retention period

By default, Claude Code deletes conversations older than 30 days from your computer. To keep them for a year, add the following to `~/.claude/settings.json`. ([Documentation](https://code.claude.com/docs/en/claude-directory))

```json
{ "cleanupPeriodDays": 365 }
```

The minimum is 1. A value of 0 causes an error.

## The process from start to finish

1. 🧠 **You** run the scan with `python3 planob.py raio-x`.
2. 🧠 **You** pick the drive, and ⚙️ the program makes the backup with `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verify the backup with `python3 planob.py conferir <cópia>`.
4. ⚙️ Run the recovery drill with `python3 planob.py ensaio <cópia>`.
5. ⚙️ Generate the handoff with `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Another AI** picks up the work. Open the same folder in that AI and ask, "Read PASSAGEM.md and finish the work."

Commands 1 through 5 run without AI. Step 6 counts toward the usage limit on your second AI’s plan.

## What was measured

On December 23, 2026, in a fictional store scenario, Claude Code built half of a checkout program and stopped. The toolkit wrote the handoff, and Codex, made by a different company, finished the program. All six checks written beforehand passed, and the test file stayed intact. This was one run on a small task. On that machine, Codex also read the user’s general instructions. The files are in [`exemplo/`](exemplo/).

Of 240 real conversations sampled, 231 were converted to readable text. The other nine contained only subagent activity. All 19 automated tests passed.

## If your account has already been blocked

Sign in and file an appeal. Anthropic asks you **not to create another account** because it also blocks accounts created to get around a block. You can export your data from the same screen, subject to possible restrictions depending on why the account was blocked. This toolkit can’t prevent, reverse, or bypass an account block. ([Official support page](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals))

Keep your Claude subscription login for Claude Code and Anthropic’s apps, as required by the terms. Use an API key in third-party apps. ([Terms](https://code.claude.com/docs/en/legal-and-compliance))

## Works well with

- [agente-claude-codex](https://github.com/inematds/agente-claude-codex) gets your instructions and skills ready for both AI tools.
- [opencode-distri](https://github.com/inematds/opencode-distri) helps you install an open-source agent.
- [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot) gives you agents that run on your computer.
- [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos) applies the same idea to GitHub.

A free educational project from [INEMA.CLUB](https://inema.club). See `LICENSE` for licensing details.
