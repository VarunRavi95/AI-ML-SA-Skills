# Rapyder AI/ML SA Toolkit

`sa-orchestrator` coordinates 24 specialist Codex skills for presales, AI/ML engineering, delivery, and SA leadership. You can also invoke each specialist directly.

## Start here

Open this checkout in Codex to use its [project skills](.agents/skills). Run `$sa-orchestrator PLAN` when you want to review the proposed skills, deliverables, and approval gates before starting work.

For Windows user-level installation across local projects, run from the repository root:

```powershell
python scripts/validate.py
.\scripts\install-skills.ps1 -Scope User -Priority All
```

The installer skips existing copies by default. Open a new Codex session after installing. For a phased installation, `P0` includes the orchestrator and the core presales skills. Install `All` if you want every route available.

## Typical requests

| Task | Example prompt |
| --- | --- |
| New discovery | `$sa-orchestrator` Extract the problem statement from these notes and propose the AWS shortlist for approval. |
| Inference platform | `$sa-orchestrator PLAN` Design a route for an on-prem LLM endpoint with defined latency and concurrency targets. |
| Scope change | `$sa-orchestrator REVIEW` Identify all affected artifacts after the approved model provider changed. |
| Proposal review | `$sa-proposal-reviewer` Check the SoW, architecture, pricing, WBS, and acceptance criteria for inconsistencies. |

## Repository guide

| Path | Purpose |
| --- | --- |
| [.agents/skills](.agents/skills) and [skill-index.json](skill-index.json) | Skill instructions, support files, priorities, and prompts |
| [Routing catalogue](.agents/skills/sa-orchestrator/references/routing.md) | Specialist selection and approval gates |
| [Playbooks](playbooks) and [knowledge](knowledge/README.md) | Common workflows and reusable engineering guidance |
| [Templates](templates) and [schemas](schemas/README.md) | Opportunity context and artifact outlines for separate private customer workspaces |
| [User manual](USER-MANUAL.md) and [changelog](CHANGELOG.md) | Installation, maintenance, and changes |
| [Evaluations](evals/README.md) | Static checks and manual Codex acceptance cases |

Keep customer artifacts, credentials, and live engagement data in a separate authorized workspace. Store reusable templates and synthetic examples here.
