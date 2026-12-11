# Quick start ? SA Orchestrator

This repository includes the orchestrator and its 24 specialists under `.agents/skills/`. Open the checkout in Codex, or follow the [installer guide](../../../../USER-MANUAL.md) to use the skills from separate local projects. `P0` includes the orchestrator and its core presales specialists. Install `All` to make every route available.

Open a fresh Codex session and explicitly invoke `$sa-orchestrator` via the skill picker or prompt. Keep real opportunity context and customer artifacts in the authorized customer workspace.

## Daily prompt examples

- `$sa-orchestrator` Process the meeting notes. Give me the problem statement and discovery questions only.
- `$sa-orchestrator FULL` Run presales from the attached RFP to a draft SoW. Preserve approval gates and pause only where required.
- `$sa-orchestrator` Customer removed Bedrock and retained Quick. Identify the impact on all approved artifacts and propose the delta; do not overwrite originals.
- `$sa-orchestrator REVIEW` Review the current SoW, pricing, WBS and architecture. Return blockers and fixes, no edits.
- `$sa-orchestrator PLAN` Plan a benchmark of this inference paper with resource budget and measurable success criteria.
- `$sa-orchestrator RESUME` Continue from the latest checkpoint; the exact service shortlist in the previous message is approved.

Modes are instruction words, not CLI flags. Use ordinary natural language; AUTO is the default. Run the manual acceptance cases before adopting as a team standard. No native skill dispatch API, execution daemon, background job or cloud credentials are included.

