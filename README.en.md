# AI Plan B

[![AI Plan B: If your account gets blocked, your work can carry on](guia/assets/banner-en.jpg)](https://inematds.github.io/plano-b-da-ia/guia/en/)

**🇧🇷 [Português](README.md) · 🇺🇸 [English](README.en.md) · 🇪🇸 [Español](README.es.md)**

## What it is

On December 16, 2026, a member of the Claude Code team acknowledged that legitimate accounts had been blocked alongside accounts flagged for abuse. If that happens to your account tomorrow, how much of your work will you still have? AI Plan B is a free toolkit for people who use Claude Code or Codex every day. It shows what’s at risk on your computer, saves a verified copy of your conversations, skills, and instructions, and writes a handoff so another AI can pick up where the first one left off. It requires Python 3.9 or later. Back up your project files, including code and documents, separately.

## 📖 User guide

Full guide **https://inematds.github.io/plano-b-da-ia/guia/en/** · Build it from scratch **[PLAYBOOK.en.md](PLAYBOOK.en.md)** · Worksheet to fill out **[FICHA-PLANO-B.en.md](FICHA-PLANO-B.en.md)**

🎬 Video (in Portuguese): https://www.youtube.com/watch?v=oVATZb45Fgc

## Ask your AI to walk through it with you

```
Read the repository at https://github.com/inematds/plano-b-da-ia (README and planob.py).
Explain in plain language what it backs up and what it can’t access. Don’t change anything yet.
Once I say yes:
1. Download the toolkit into a folder of mine and run the tests.
2. Run the audit and tell me what’s at risk without showing any conversation content.
3. Ask me which drive to save the backup to. Show me the size first (--simular) and only copy the files once I say yes.
4. Verify the backup, run the drill, and tell me what was missing.
5. Help me fill out FICHA-PLANO-B.en.md with my second AI, where everything is stored, and what’s only in the cloud.
6. Ask me which project to test, write the handoff, and show me the text so I can remove anything private.
   Then tell me how to open the same folder in my second AI and what to paste into it.
Never send the backup over the internet or upload it to a public repository.
```

## How much it costs

The guide and the kit are free, and the program doesn't charge for use. You need a computer with Claude Code or Codex, disk space, and, to keep working, a second AI, which uses the allowance from its own plan. Plan pricing: check the official website.

- **🧠 AI:** If you ask, your AI installs the kit and helps with the worksheet. If you get blocked, the second AI reads the handoff and picks up the work. This uses the allowance from each AI's plan.
- **⚙️ Software, no AI:** The scan, backup, backup check, conversation reader, handoff, and drill all run on your computer, without calling an AI and without using the internet.

## What’s in the toolkit

This toolkit helps you keep working if your AI account is blocked. Here’s what you get:

**One program (`planob.py`) that does 6 things:**

| Feature | What it does | Command |
|---|---|---|
| Scan | Shows what’s on your computer and how many Claude Code conversations may disappear within 7 days | `raio-x` |
| Backup | Saves conversations, skills, and instructions to your disk | `guardar` |
| Backup check | Checks whether the backup is complete | `conferir` |
| Conversation reader | Converts backed-up conversations into text you can open without your account | `ler` |
| Handoff | Writes a summary so another AI can pick up where you left off | `passar` |
| Drill | Simulates an account lockout and shows what you’d be missing | `ensaio` |

**Also included:**

- **[Plan B Worksheet](FICHA-PLANO-B.en.md)**: a worksheet for recording what you use, where to find it, and what can take over.
- **[Playbook](PLAYBOOK.en.md)**: step-by-step instructions for setting everything up from scratch.
- **[Worked example](exemplo/)**: a fictional shop’s case, including the handoff one AI left for another.
- **[23 tests](testes/)**: check that the program works on your computer.

---

## Technical setup

The toolkit consists of a single file, `planob.py`, and uses only the standard library in Python 3.9 or later. It works offline, makes no AI calls, and leaves your files intact. Your second AI receives the handoff and can read files in the project folder. Check your contract first if it contains client data. Tested on Linux with Python 3.12 on December 23, 2026. macOS uses the same folders. Neither macOS nor Windows was tested.

```bash
git clone https://github.com/inematds/plano-b-da-ia
cd plano-b-da-ia
python3 -m unittest discover -s testes -p 'teste_*.py'
```

| Command | What it does | Does it change anything? |
|---|---|---|
| `python3 planob.py raio-x` | counts conversations, skills, and instructions and flags which projects have conversations that Claude Code will delete | no |
| `python3 planob.py guardar <drive>` | creates a dated, verified backup. `--dias 30` includes only recent conversations. `--simular` only shows the size | only creates the backup |
| `python3 planob.py conferir <backup>` | checks each file against its recorded fingerprint and reports any files that weren’t copied | no |
| `python3 planob.py ler <backup> <output>` | converts conversations to text you can open in any editor | only creates the text output |
| `python3 planob.py passar <project>` | writes `PASSAGEM.md` from the latest conversation for that folder. `--copia <backup>` uses the backup | creates a file |
| `python3 planob.py ensaio <backup>` | simulates an account block and reports what you can recover and what’s missing | no |

**Where it looks** — `~/.claude` (or `CLAUDE_CONFIG_DIR`), `~/.codex` (or `CODEX_HOME`), and `~/.agents/skills`.

**What it intentionally leaves out** — Login and key files (`.credentials.json`, `auth.json`, `.env`, `*.pem`…). It also skips configuration files (`settings.json`, `config.toml`) because they often contain connector keys. Keep a separate record of any changes you made to those files. If a top-level item such as `~/.claude/skills` or `CLAUDE.md` is a symbolic link, the program shows where it points and copies from that location. It follows nested links that point outside those locations only when the target is an entire skill. It skips and lists the rest. **Conversations are copied in full.** If you typed a password in one, the backup contains it. Only your user account can access the backup folder. Use a drive you own, preferably an encrypted one.

**What it can’t reach** — Web chats and cloud-only projects (request an export from your account), and your project files (use git or your existing backup).

### The 30-day limit

By default, Claude Code deletes conversations older than 30 days from your computer. [Documentation](https://code.claude.com/docs/en/claude-directory)

To keep them for a year, add the following to `~/.claude/settings.json`.

```json
{ "cleanupPeriodDays": 365 }
```

The minimum is 1. Setting it to 0 produces an error.

## The process, from start to finish

1. 🧠 **You** run the audit with `python3 planob.py raio-x`.
2. 🧠 **You** pick the drive and ⚙️ the program runs the backup with `python3 planob.py guardar /media/meu-disco --dias 90`.
3. ⚙️ Verify the backup with `python3 planob.py conferir <backup>`.
4. ⚙️ Run the account-block drill with `python3 planob.py ensaio <backup>`.
5. ⚙️ Write the handoff with `python3 planob.py passar ~/projetos/loja`.
6. 🤖 **Another AI** picks up the work. Open the same folder in it and ask “Read PASSAGEM.md and finish the work.”

Commands 1 through 5 use no AI. Step 6 counts toward your usage limit on the second AI’s plan.

## What we measured

On December 23, 2026, we tested the toolkit on a fictional store project. Claude Code built half of a checkout program and stopped. The toolkit wrote the handoff, and Codex, made by a different company, finished the program. All 6 checks written before the handoff passed, and the test file stayed intact. This was a single run on a small task. Codex also read the owner’s global instructions on that machine. [Example files](exemplo/)

To test conversation parsing, we randomly selected 120 Claude Code conversations and 120 Codex conversations from a machine used daily. They ranged from 2 KB to 3 MB, and we ran them through the `conversa` function. Of those, 231 contained readable messages. The remaining 9 contained only subagent activity. The conversations are private and aren’t included here. All 23 automated tests passed.

## If your account is already blocked

Sign in to your account and submit an appeal. Anthropic asks you **not to create another account**, since accounts created to bypass a block are also blocked. You can export your data from the same screen, subject to restrictions that may depend on the reason for the block. [Official guidance](https://support.claude.com/en/articles/8241253-safeguards-warnings-and-appeals) This toolkit cannot prevent, reverse, or bypass an account block.

The terms reserve Claude subscription sign-in for Claude Code and Anthropic’s apps. Use an API key in third-party apps. [Terms](https://code.claude.com/docs/en/legal-and-compliance)

## Works well with

- Prepare instructions and skills for both AIs. [agente-claude-codex](https://github.com/inematds/agente-claude-codex)
- Install an open-source AI agent. [opencode-distri](https://github.com/inematds/opencode-distri)
- Run agents on your own computer. [seu-time-no-openbot](https://github.com/inematds/seu-time-no-openbot)
- Apply the same idea to GitHub. [protegendo-seus-repos](https://github.com/inematds/protegendo-seus-repos)

A free educational project from [INEMA.CLUB](https://inema.club). See `LICENSE` for licensing details.
