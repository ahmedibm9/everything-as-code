# Installation (manual, no installer)

Copy each desired directory `skills/eac-*/` with its `SKILL.md` and `references/` intact. Do not install the repository as a single nested skill. Use a new project first; inspect destination paths and avoid overwriting unrelated same-name skills. All specialists can be installed individually; Core is recommended for cross-domain work.

| Host | Project location | User location | Explicit invocation |
|---|---|---|---|
| Codex CLI/IDE | `.agents/skills/` | `~/.agents/skills/` | `$eac-core` or select in `/skills` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` | `/eac-core` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` | Ask to load `eac-core` using the skill tool |

`~` is the user home (on Windows, usually `%USERPROFILE%`). OpenCode also discovers compatible `.agents/skills/` and `.claude/skills/`; avoid duplicate copies in overlapping roots. In Codex, use the skills picker or explicit invocation if the installed version omits descriptions. Restart/reload the agent if skills do not appear; confirm with its native skill listing. Do not assume the host can invoke a second skill automatically; explicitly mention the required specialists, or give the path to the local SKILL.md and ask the agent to read it. If skill loading is unsupported, the file remains usable as ordinary instructions, not as evidence of native activation.

Example PowerShell (from extracted repository, after checking destination): `Copy-Item -Path .\skills\eac-core -Destination .\.agents\skills\ -Recurse` (create destination first). Copy to the actual target project rather than this extracted folder if different. Copying all folders manually is equally valid. No tool installs are performed by EAC.

Official sources checked 2026-12-17: https://agentskills.io/specification ; https://learn.chatgpt.com/docs/build-skills ; https://code.claude.com/docs/en/skills ; https://opencode.ai/docs/skills/ . Verify client-specific changes before installing.
