# Rapyder AI/ML SA Toolkit

`sa-orchestrator` coordinates 25 specialist Codex skills for presales, AI/ML engineering, delivery, and SA leadership. You can also invoke each specialist directly.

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
| AWS funding pre-review | `$sa-proposal-reviewer` Review this AWS-funded PoC SoW and calculator export. Identify cost gaps and funding evidence needed for SA sign-off. |
| General proposal review | `$sa-proposal-reviewer GENERAL` Check this non-funding proposal for stale scope and mismatches across the design, pricing, WBS, and acceptance criteria. |

## Skill catalogue

| Skill | What it does | Example prompt |
| --- | --- | --- |
| [`sa-orchestrator`](.agents/skills/sa-orchestrator/SKILL.md) | Chooses the skills needed for a multi-step request, orders the work, and tracks approval gates. | `$sa-orchestrator` PLAN Map the skills, inputs, and approval gates for an on-prem LLM inference platform. |
| [`aws-solution-discovery`](.agents/skills/aws-solution-discovery/SKILL.md) | Drafts a problem statement and proposes an AWS service shortlist. Finds verified AWS references after shortlist approval. | `$aws-solution-discovery` Turn these discovery notes into a problem statement and shortlist. Stop for approval before researching reference architectures. |
| [`sa-meeting-processor`](.agents/skills/sa-meeting-processor/SKILL.md) | Extracts requirements, decisions, scope changes, and action items from transcripts, notes, or emails. | `$sa-meeting-processor` Compare these meeting notes with the approved scope. List changes, open questions, owners, and due dates where documented. |
| [`aws-technical-validation`](.agents/skills/aws-technical-validation/SKILL.md) | Verifies AWS service capabilities, regional availability, quotas, integrations, and feasibility. | `$aws-technical-validation` Verify the proposed AWS services in Mumbai. Cite the evidence and flag anything that needs an account-level check. |
| [`aws-architecture-design`](.agents/skills/aws-architecture-design/SKILL.md) | Turns approved requirements into an AWS architecture covering data flows, trust boundaries, resilience, and operations. | `$aws-architecture-design` Design the AWS deployment for this approved document-processing workload. Show the data flow, trust boundaries, and failure paths. |
| [`aws-cost-estimation`](.agents/skills/aws-cost-estimation/SKILL.md) | Builds a traceable AWS estimate with workload assumptions, billing units, and cost sensitivities. | `$aws-cost-estimation` Estimate monthly AWS costs for this workload across Dev, UAT, and Prod. Show billing units, assumptions, and exclusions. |
| [`sa-solution-narrative`](.agents/skills/sa-solution-narrative/SKILL.md) | Writes customer-facing business context, problem statements, and solution and implementation overviews. | `$sa-solution-narrative` Turn this approved architecture into a customer-facing solution overview and a phased implementation narrative. |
| [`sa-wbs-estimator`](.agents/skills/sa-wbs-estimator/SKILL.md) | Breaks implementation into tasks, owners, person-days, dependencies, and milestone exit criteria. | `$sa-wbs-estimator` Create a WBS for this four-week implementation. Reconcile person-days and identify dependencies and milestone exit criteria. |
| [`sa-acceptance-design`](.agents/skills/sa-acceptance-design/SKILL.md) | Turns requirements into measurable success criteria, test cases, and customer UAT steps. | `$sa-acceptance-design` Write five measurable PoC acceptance criteria with thresholds, test steps, evidence, and an owner for each. |
| [`sa-sow-generator`](.agents/skills/sa-sow-generator/SKILL.md) | Assembles an SoW from approved scope, architecture, pricing, effort, and acceptance criteria. | `$sa-sow-generator` Draft the SoW in our template using the approved design and WBS. Flag any commitments that still need approval. |
| [`sa-proposal-reviewer`](.agents/skills/sa-proposal-reviewer/SKILL.md) | Pre-reviews AWS Partner Funding SoWs by default, checking cost and architecture, workload fit, funding evidence, WBS, and acceptance. Use `GENERAL` for a non-funding review. | `$sa-proposal-reviewer` Pre-review this MAP SoW and flag architecture, pricing, and tagging evidence gaps. |
| [`genai-architecture-design`](.agents/skills/genai-architecture-design/SKILL.md) | Designs RAG, agentic AI, Text-to-SQL, multimodal, and conversational systems with explicit quality and cost trade-offs. | `$genai-architecture-design` Design a document RAG assistant that respects source permissions. Compare retrieval options and define the fallback path. |
| [`agent-harness-design`](.agents/skills/agent-harness-design/SKILL.md) | Designs the controls around production agents, including tool permissions, state, approvals, retries, and audit. | `$agent-harness-design` Review this multi-tenant agent design. Specify tool authorization, approval points, execution limits, and audit evidence. |
| [`llm-inference-sizing`](.agents/skills/llm-inference-sizing/SKILL.md) | Estimates model and KV-cache memory, candidate GPU capacity, concurrency, and benchmark requirements. | `$llm-inference-sizing` Size an on-prem 32B model for 8K-token contexts and 20 concurrent requests. Give candidate GPU configurations and a load-test plan. |
| [`mlops-architecture-design`](.agents/skills/mlops-architecture-design/SKILL.md) | Designs model lifecycle workflows covering versioning, deployment, rollout, rollback, monitoring, and governance. | `$mlops-architecture-design` Design deployment and operations for this existing model. Include versioning, canary rollout, rollback, and quality monitoring. |
| [`ai-evaluation-engineering`](.agents/skills/ai-evaluation-engineering/SKILL.md) | Defines reproducible test datasets, metrics, baselines, regression suites, and pass/fail release gates. | `$ai-evaluation-engineering` Build a regression suite for this RAG assistant covering answer correctness, citation quality, latency, and cost. |
| [`sa-demo-builder`](.agents/skills/sa-demo-builder/SKILL.md) | Builds a repeatable demo with fixtures, setup instructions, cost controls, and a fallback path. | `$sa-demo-builder` Scaffold a demo for this approved agent flow using synthetic data. Include setup, rehearsal steps, and a mock fallback. |
| [`ai-research-to-poc`](.agents/skills/ai-research-to-poc/SKILL.md) | Turns a paper or technical finding into a testable hypothesis, experimental plan, and potential customer application. | `$ai-research-to-poc` Turn this inference optimization paper into a benchmark plan with a baseline, controls, metrics, and a time budget. |
| [`sa-accelerator-packaging`](.agents/skills/sa-accelerator-packaging/SKILL.md) | Packages a validated demo or PoC for reuse with setup, evidence, ownership, and limitations. | `$sa-accelerator-packaging` Package this tested PoC for another SA to run. Include setup, known limits, a validation checklist, and an owner. |
| [`sa-opportunity-qualification`](.agents/skills/sa-opportunity-qualification/SKILL.md) | Assesses business value, technical feasibility, customer readiness, and the next decision. | `$sa-opportunity-qualification` Qualify this opportunity for a PoC. Identify the evidence, gaps, and next decision before we commit effort. |
| [`sa-poc-to-production`](.agents/skills/sa-poc-to-production/SKILL.md) | Identifies what a PoC needs for production, including operating ownership, hardening, costs, and rollout gates. | `$sa-poc-to-production` Create a production transition plan for this accepted PoC with readiness criteria, rollout phases, and rollback triggers. |
| [`sa-delivery-handover`](.agents/skills/sa-delivery-handover/SKILL.md) | Transfers approved scope, commitments, evidence, dependencies, and open risks to delivery. | `$sa-delivery-handover` Prepare the delivery kickoff pack from the approved SoW and test evidence. Call out owners, open risks, and dependencies. |
| [`sa-weekly-pipeline-review`](.agents/skills/sa-weekly-pipeline-review/SKILL.md) | Summarizes opportunity status, readiness, blockers, owners, and next actions from the available evidence. | `$sa-weekly-pipeline-review` Review this week's opportunity tracker. Prioritize proposal blockers and list each next action with its owner. |
| [`sa-team-enablement`](.agents/skills/sa-team-enablement/SKILL.md) | Designs workshops, practical labs, and assessments around SA skill gaps. | `$sa-team-enablement` Plan a two-hour workshop on agent evaluation with a practical lab, assessment rubric, and follow-up exercise. |
| [`ai-strategy-and-business-case`](.agents/skills/ai-strategy-and-business-case/SKILL.md) | Builds AI roadmaps, BRDs, leadership pitches, and ROI models with explicit assumptions and evidence. | `$ai-strategy-and-business-case` Draft an investment case for an internal agent platform. Compare options, show ROI assumptions, and define success measures. |
| [`create-architecture-diagram`](.agents/skills/create-architecture-diagram/SKILL.md) | Turns an approved architecture into editable draw.io source and readable PNGs. Uses exact provider icons when requested and checks every exported page. | `$create-architecture-diagram` Diagram this approved AWS inference design using official AWS icons. Deliver the editable source and a PNG for every page. |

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
