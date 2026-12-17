# Everything as Code — Precision Edition v2.0.0

A normal, portable Agent Skill for high-fidelity code-driven production. All files are Markdown. No independent CLI, daemon, capability engine, server, installer, runtime, automatic skill discovery or dependency bundle is included. It directs the host agent to use its existing tools and available specialist libraries, and to verify actual outputs.

## Installation

Extract the ZIP and copy the entire `everything-as-code` folder to the skills directory for your agent. Replace v1 only after backing up any local edits.

| Agent | Project-level folder | User-level folder |
|---|---|---|
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| OpenCode | `.opencode/skills/` | `~/.config/opencode/skills/` |

`~` refers to the user's home folder (on Windows normally `%USERPROFILE%`). Reload the agent if necessary. Paths may vary with client version and configuration. Official references: https://agentskills.io/specification ; https://developers.openai.com/codex/skills/ ; https://code.claude.com/docs/en/skills ; https://opencode.ai/docs/skills/ . For any other compatible agent, use its documented skills installation process, or explicitly ask it to read SKILL.md and the relevant references.

## Use

Codex: `$everything-as-code` or select the skill. Claude Code: `/everything-as-code`. OpenCode: explicitly ask to load `everything-as-code`.

General invocation:

> Use everything-as-code. Produce the actual requested artifact through code with the highest achievable fidelity and professional quality. Preserve all references, exact requirements and native editability. Choose the most accurate suitable toolchain. Render, inspect, measure, correct and retest before delivery. Provide source, final usable files and an honest record of measured accuracy, tests and unresolved limitations.

Add “Code-only: no image-generation APIs” when desired. For exact clones specify a reference and any measurable target or tolerance. For original designs request genuinely distinct concepts. Do not request artificial novelty for a faithful recreation.

## Files

- SKILL.md — core instructions and activation metadata.
- references/precision-protocol.md — fidelity measurement, acceptance criteria, tolerances and iterative correction.
- references/visual-craft.md — domain-specific professional visual quality.
- references/tool-atlas.md — 30+ example production routes and how to discover others.
- references/creative-diversity.md — distinct outputs and consistent identity.
- references/verification.md — domain checks and evidence levels.
- references/evals.md — manual regression prompts, not executed benchmark results.

There are eight Markdown files including this README. No code needs to be executed to install the skill. Host agents may write and execute artifact-production code during tasks as authorized.

## Release scope and limitations

V2 strengthens precision contracts, measurable reference matching, engineering units and tolerances, visual craftsmanship, defect correction, round-trip export and truthful delivery gates. It removes the optional v1 integrity script to keep the distribution instructions-only. Tool availability, reference quality, permissions, model judgment and compute constrain results. No guaranteed universal accuracy percentage, worldwide uniqueness or physical certification. Package structure and internal links are checked; real task performance must be evaluated separately in each agent.
