# AI Plan B

[![AI Plan B: If your account gets blocked, your work can continue](guia/assets/banner-en.jpg)](https://inematds.github.io/plano-b-da-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

On December 16, 2026, a member of the Claude Code team acknowledged that legitimate accounts had been blocked alongside accounts involved in abuse. If that happened to your account tomorrow, what would you still have access to? AI Plan B is a free toolkit for people who use Claude Code or Codex every day. It shows you what’s at risk on your computer, saves a verified copy of your conversations, skills, and instructions, and writes a handoff so another AI can pick up where the first one left off. It requires Python 3.9 or later. Back up your project files, including code and documents, separately.

## 📖 User guide

Full guide: **https://inematds.github.io/plano-b-da-ia/guia/en/** · Build it from scratch: **[PLAYBOOK.md](PLAYBOOK.en.md)** · Worksheet: **[FICHA-PLANO-B.md](FICHA-PLANO-B.en.md)**

## Ask your AI to walk through it with you

```
Read the repository at https://github.com/inematds/plano-b-da-ia (README and planob.py).
Explain in plain language what it backs up and what it can't access. Don't change anything yet.
Once I say yes:
1. Download the toolkit into a folder of mine and run the tests.
2. Run the audit and tell me what's at risk without showing the contents of my conversations.
3. Ask me which drive to save the backup on. Show me the size first (--simular) and only copy once I say yes.
4. Verify the backup, run the recovery drill, and tell me what was missing.
5. Help me fill out FICHA-PLANO-B.md with my second AI, where everything is stored, and what's only in the cloud.
6. Ask me which project to test, write the handoff, and show me the text so I can remove anything private.
   Then tell me how to open the same folder in my second AI and what to paste into it.
Never upload the backup to the internet or put it in a public repository.
```

---

## Technical setup

The toolkit consists of a single file, `planob.py`, and uses the Python 3.9+ standard library. It never connects to the internet, calls an AI, or deletes any of your files. The second AI receives the handoff and whatever it reads in the folder. If client data is involved, check your contract first. Tested on Linux with Python 3.12 (December 23, 2026). macOS uses the same folders. Neither macOS nor Windows was tested.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Command | What it does | Does it change anything? |
|---|---|---|
| `python3 planob.py raio-x` | Counts conversations, skills, and instructions and identifies the projects whose conversations Claude Code is set to delete | No |
| `python3 planob.py guardar <disco>` | Makes a dated backup with file fingerprints. `--dias 30` includes only recent conversations. `--simular` only shows the size. | Only creates the backup |
| `python3 planob.py conferir <cópia>` | Checks each file against its recorded fingerprint and reports anything that wasn’t copied | No |
| `python3 planob.py ler <cópia> <saída>` | Converts conversations to text you can open in any editor | Only creates the text output |
| `python3 planob.py passar <projeto>` | Writes `PASSAGEM.md` from the latest conversation in that folder. Use `--copia <cópia>` to read from the backup. | Creates one file |
| `python3 planob.py ensaio <cópia>` | Simulates an account block and reports what was recovered and what’s missing | No |

**Where it looks:** `~/.claude` (or `CLAUDE_CONFIG_DIR`), `~/.codex` (or `CODEX_HOME`), and `~/.agents/skills`.

**What it deliberately leaves out:** Login and key files (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). It copies settings files (`settings.json`, `config.toml`) with sensitive fields masked. In JSON, that means everything under `env` and `headers`. In TOML, it means fields whose names indicate keys, passwords, or tokens. It skips symlinks that point outside those folders, except when a symlink points to an entire skill. **Conversations are backed up in full.** If you typed a password in one, it’s in the backup. Only your user account can access the backup folder. Use a drive you control, preferably an encrypted one.

**What it can’t access:** Web chats and cloud-only projects (request an export from your account), as well as your project files (use git or your usual backup).

### The 30-day limit

By default, Claude Code deletes conversations older than 30 days from your computer ([documentation](https://code.claude.com/docs/en/claude-directory)). To keep them for a year, add this to `~/.claude/settings.json`:

```json
{ "cleanupPeriodDays": 365 }
```

The minimum is 1. A value of 0 causes an error.

## The process, from start to finish

1. 🧠 **You** run the audit with `python3 planob.py raio-x`.
2. 🧠 **You** choose the drive and ⚙️ the program makes the backup with `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verify the backup with `python3 planob.py conferir <cópia>`.
4. ⚙️ Run the recovery drill with `python3 planob.py ensaio <cópia>`.
5. ⚙️ Write the handoff with `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Another AI** picks up the work. Open the same folder in it and ask, “Read PASSAGEM.md and finish the work.”

Steps 1 through 5 run without AI. Step 6 counts toward your usage limit on the second AI’s plan.

## What we measured

On December 23, 2026, we ran a test with a fictional store. Claude Code built half of a checkout program and stopped. The toolkit wrote the handoff, and Codex, from a different company, finished the program. All six checks defined in advance passed, and the test file stayed intact. This was a single run on a small task. On that machine, Codex also read the owner’s general instructions. The files are in [`exemplo/`](exemplo/).

To test conversation parsing, we randomly sampled 120 Claude Code conversations and 120 Codex conversations, ranging from 2 KB to 3 MB, from a computer in daily use. We ran them through the `conversa` function. Of those, 231 contained readable messages. The other 9 contained only subagent activity. The conversations are private and are omitted here. All 23 automated tests passed.

## If your account has already been blocked

Sign in and submit an appeal. Anthropic asks you **not to create another account**, because it also blocks accounts created to get around a ban. You can export your data from the same screen, subject to possible restrictions depending on why the account was blocked ([official support page](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals)). This toolkit cannot prevent, reverse, or bypass an account block.

Keep your Claude subscription sign-in within Claude Code and Anthropic’s own apps, as required by the [terms](https://code.claude.com/docs/en/legal-and-compliance). Use an API key in other programs.

## Works well with

- [agente-claude-codex](https://github.com/inematds/agente-claude-codex) helps you set up instructions and skills for both AIs.
- [opencode-distri](https://github.com/inematds/opencode-distri) helps you install an open-source AI agent.
- [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot) gives you agents that run on your own computer.
- [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos) applies the same idea to GitHub.

A free educational project from [INEMA.CLUB](https://inema.club). See `LICENSE` for the license.
