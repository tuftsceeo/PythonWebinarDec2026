# LEGO guide for AI coding assistants

These files teach an AI assistant (GitHub Copilot, Claude, ChatGPT, Gemini and others) how the `legoeducation`
package works: the program structure, every function, data field and constant, and the rules that trip people up
(like "no hardware commands inside callbacks"). The guide is self-contained, so it works even when the assistant can't search the web.

All three files hold the same guide. **Copy the one for your tool into your own project folder:**

| Your assistant | Copy this | Where it goes in your project |
|---|---|---|
| GitHub Copilot (VS Code) | the `.github` folder (contains `copilot-instructions.md`) | top level: `your-project/.github/copilot-instructions.md` |
| Claude Code | `AGENTS.md` **and** `CLAUDE.md` | top level (`CLAUDE.md` just points to `AGENTS.md`) |
| Codex, Cursor, Gemini CLI and other agents | `AGENTS.md` | top level |
| A chat website (ChatGPT, Claude, Gemini, Copilot) | `AGENTS.md` | attach it (or paste its text) at the start of the chat, or save it in a chat "project" so every chat uses it |

Not sure? Copy all three; they don't conflict.

> **Can't see `.github`?** Names starting with a dot are hidden on a Mac (in Finder press `Cmd+Shift+.`) and on some Windows
> setups. Creating the folder in VS Code's Explorer always works: **New Folder**, then type `.github`.

Written for `legoeducation` 1.2.0 and checked against it. If `pip show legoeducation` reports a newer version, check this
repository for an updated guide. Shared under CC BY 4.0: keep the note at the top of the file when you share it.
