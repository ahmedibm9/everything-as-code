# Everything as Code — EAC v1.0

A portable, code-first meta-skill for AI coding agents. It guides tool discovery, artifact generation, creative diversity, and verification. It is not a rendering engine and does not bundle external software or API credentials.

## Install (local or project)

Extract the ZIP. Copy the entire `everything-as-code` directory, not just SKILL.md, to the appropriate skills directory:

| Agent | All local projects | One project (relative to root) |
|---|---|---|
| Codex | `~/.agents/skills/` | `.agents/skills/` |
| Claude Code | `~/.claude/skills/` | `.claude/skills/` |
| OpenCode | `~/.config/opencode/skills/` | `.opencode/skills/` |

On Windows, `~` is typically `%USERPROFILE%` (PowerShell `$HOME`). OpenCode also discovers `.agents/skills` and `.claude/skills` in supported versions, so a separate copy may not be needed. Restart/reload the agent if the skill does not appear. For cloud environments, place it in the repository or use the product's supported skill installation workflow. Do not overwrite an existing skill without checking it.

Official references: https://agentskills.io/specification ; https://developers.openai.com/codex/skills/ ; https://code.claude.com/docs/en/skills ; https://opencode.ai/docs/skills/

## Invoke

- Codex: `$everything-as-code` or select it from `/skills`.
- Claude Code: `/everything-as-code` followed by your task.
- OpenCode: ask explicitly to load `everything-as-code` and perform the task.

Example: “Use everything-as-code. Build a procedural animated mascot with idle, happy and walking states. Deliver the working web implementation, source, and preview. Do not use image generation.”

For tools that do not discover Agent Skills, give the agent access to the folder and ask it to read SKILL.md and relevant reference files before working.

## Files

- SKILL.md — core workflow and triggers.
- references/tool-atlas.md — tool routing across 30+ domains and open-ended discovery.
- references/creative-diversity.md — originality/variation workflow.
- references/verification.md — artifact-specific quality checks.
- references/evals.md — manual behavior evaluation prompts.
- scripts/audit_artifacts.py — optional read-only integrity helper (Python 3.8+).

Optional helper usage: `python scripts/audit_artifacts.py path/to/output.svg path/to/config.json` (run from skill folder, adjust output paths). It checks basic integrity only. No dependency installation or external actions occur automatically.

## Limitations

Agent compliance and available tools vary. A skill does not grant permissions or install CAD, video, font or other programs. Native exports and visual quality require the corresponding toolchain and validation. The skill favors code-first, not code-at-all-costs. Originality checks cannot guarantee worldwide uniqueness. The evaluation prompts are provided for future runtime testing; this release is not a benchmark-certified skill.
