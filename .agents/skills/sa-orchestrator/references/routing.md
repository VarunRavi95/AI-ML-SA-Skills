# Routing catalogue

These routing hints map requests to the toolkit's specialists. Load the instructions for the selected skills. `→` means dependency order; `+` means related steps (parallel only if independent and supported). A missing prerequisite may be satisfied by current, verified artifacts instead of rerunning its skill. Preserve all specialist gates. A full workflow can span turns.

## Common routes

| User intent | Default route | Conditional additions / gates |
|---|---|---|
| Meeting notes, transcript, feedback | `sa-meeting-processor` | If new discovery requested, add discovery; if scope change, use change route below. |
| New AWS discovery | `sa-meeting-processor` (if raw notes need processing) → `aws-solution-discovery` | `sa-opportunity-qualification` if opportunity readiness is requested; confirm cloud and shortlist approval per discovery skill. |
| Feature feasibility / AWS service comparison | `aws-technical-validation` | Architecture or cost skill only if requested/needed; mark unsupported or unverified. |
| HLD / LLD design | `aws-technical-validation` (for unresolved AWS claims) → `aws-architecture-design` for AWS | Select applicable domain design and validation skills for non-AWS. Use approved design inputs or mark the design draft. |
| Editable draw.io architecture diagram and PNGs | `create-architecture-diagram` with an approved design | For requirements only or a proposed design, route to the applicable design and validation skills first. Wait until the exact design is approved before drawing. For a conflicting or unsupported flow, return the issue to the design owner. |
| RAG, agents, Text-to-SQL, voice, multimodal design | `genai-architecture-design` | `agent-harness-design` for production agents, `ai-evaluation-engineering` for acceptance, AWS validation/design for AWS deployment. |
| Production agentic platform | `agent-harness-design` + `genai-architecture-design` | `ai-evaluation-engineering`, `ai-strategy-and-business-case`, `aws-architecture-design` or `aws-cost-estimation` only for requested deliverables. |
| GPU / LLM inference sizing | `llm-inference-sizing` | `aws-cost-estimation` for AWS cost; `ai-evaluation-engineering` for benchmark; non-AWS cost based on relevant verified vendor rates, not AWS proxy. |
| ML lifecycle / deployment | `mlops-architecture-design` | Add `ai-evaluation-engineering`, AWS validation or design as needed. |
| Pricing / workload / calculator | `aws-cost-estimation` | `llm-inference-sizing` for self-hosted models; `aws-technical-validation` when feature/price unit disputed. Do not rerun discovery when inputs are already agreed. |
| Solution/implementation narrative | `sa-solution-narrative` | Use latest architecture and preserve approved problem statement. |
| WBS / milestones / effort | `sa-wbs-estimator` | Add `sa-acceptance-design` if test or acceptance scope unresolved; distinguish elapsed duration and effort. |
| Success criteria, UAT, evaluation | `sa-acceptance-design` | `ai-evaluation-engineering` for AI quality, safety and reproducible metrics. |
| Proposal / SoW from approved design | Missing prerequisites only → `sa-solution-narrative` → `sa-sow-generator` → `sa-proposal-reviewer GENERAL` | If AWS Partner Funding pre-review is requested, use the reviewer's default mode. Add missing pricing, WBS, or acceptance work as needed. Keep draft status if approvals are outstanding. |
| AWS Partner Funding SoW or funding-readiness review | `sa-proposal-reviewer` | Use the applicable funding program checks and verify current terms before drawing an eligibility conclusion. |
| Explicit general proposal, pricing, or architecture consistency review | `sa-proposal-reviewer GENERAL` | Add a specific validator or calculator when needed to verify a finding. Review source artifacts read-only. |
| Scope revision / change request | `sa-meeting-processor` → impact analysis → affected specialists → `sa-proposal-reviewer GENERAL` | Propose pending changes for approval. Use the default reviewer mode if the user asks to re-review AWS Partner Funding. |
| Paper, blog, repository → engineering experiment | `ai-research-to-poc` → `ai-evaluation-engineering` (when benchmark needed) | `llm-inference-sizing` for inference resource budget, `sa-demo-builder` if implementation requested. |
| Demo / prototype / accelerator | `sa-demo-builder` → `ai-evaluation-engineering` (as applicable) | `sa-accelerator-packaging` after actual validation, not merely a planned experiment. |
| PoC to production | `sa-poc-to-production` | Add architecture, cost, acceptance, evaluation, WBS as required; `sa-delivery-handover` for transfer. |
| Delivery handover | `sa-delivery-handover` | `sa-proposal-reviewer GENERAL` if scope consistency needs verification. |
| Opportunity qualification | `sa-opportunity-qualification` | Discovery and validation only where readiness hinges on them. |
| Weekly team or opportunity review | `sa-weekly-pipeline-review` | Qualification, proposal reviewer or team enablement for selected follow-ups only; no invented pipeline data. |
| Training / skill gap / workshop | `sa-team-enablement` | Demo builder or research-to-PoC if practical lab development requested. |
| BRD / leadership pitch / AI roadmap / ROI | `ai-strategy-and-business-case` | Harness design, architecture, cost and evaluation specialists where required by investment decision. |

## FULL: end-to-end presales path

1. Ingest: `sa-meeting-processor`; qualify when needed with `sa-opportunity-qualification`.
2. Discover: `aws-solution-discovery` for AWS; wait for required cloud and shortlist approval. For non-AWS use generic discovery reasoning and relevant domain specialists, explicitly flag absence of a provider-specific skill.
3. Validate/design: `aws-technical-validation` → relevant domain specialist(s) → `aws-architecture-design` for AWS. Resolve unsupported capabilities or mark blockers.
4. Estimate/validate: `aws-cost-estimation` (AWS), `sa-wbs-estimator`, `sa-acceptance-design`; iterate across assumptions until aligned or explicitly conditional.
5. Assemble: `sa-solution-narrative` → `sa-sow-generator` → `sa-proposal-reviewer GENERAL`. Use the reviewer's default mode for requested AWS Partner Funding pre-reviews. If review finds material issues, propose fixes and rerun the affected checks after permitted changes. Keep external release pending explicit approval.
6. Only when separately requested: PoC/production transition, handover, demos, accelerator packaging.

## Specialist roles (fallback mapping)

When a file cannot be loaded, do not masquerade as the skill. Use a safe generic draft for its role only if permissible; report the missing procedure. A fallback must never evade an approval gate or fabricate validation.

| Skill | Role |
|---|---|
| `aws-solution-discovery` | Problem statement, cloud, service shortlist approval, verified AWS blog research. |
| `sa-meeting-processor` | Extract decisions, requirements, dependencies and changes. |
| `aws-technical-validation` | Verify region, service, integration, quota and capability evidence. |
| `aws-architecture-design` | AWS design, data flow, trust boundaries and recovery. |
| `create-architecture-diagram` | Editable draw.io source and native PNG exports from an approved architecture. |
| `aws-cost-estimation` | Workload and unit economics, official prices and calculator inputs. |
| `sa-solution-narrative` | Customer-facing solution and implementation story. |
| `sa-wbs-estimator` | Tasks, effort, dependencies and milestones. |
| `sa-acceptance-design` | Acceptance thresholds, test methods and UAT. |
| `sa-sow-generator` | Assemble versioned scope and deliverables. |
| `sa-proposal-reviewer` | Default AWS Partner Funding pre-review and internal readiness recommendation; pass `GENERAL` for non-funding consistency review. |
| `genai-architecture-design` | RAG, agents, SQL, multimodal and model patterns. |
| `agent-harness-design` | Tool authorization, orchestration, state, evaluation and control plane. |
| `llm-inference-sizing` | Memory, throughput, latency and benchmarking. |
| `mlops-architecture-design` | Model lifecycle and operational design. |
| `ai-evaluation-engineering` | Datasets, metrics, reproducible tests and release gates. |
| `sa-demo-builder` | Safe, reproducible prototype. |
| `ai-research-to-poc` | Primary-source analysis and falsifiable experiment. |
| `sa-accelerator-packaging` | Package validated reusable implementation. |
| `sa-opportunity-qualification` | Readiness, risk and next action. |
| `sa-poc-to-production` | Production gaps, hardening and adoption. |
| `sa-delivery-handover` | Ownership, scope and evidence transfer. |
| `sa-weekly-pipeline-review` | Priorities, blockers, ownership and evidence. |
| `sa-team-enablement` | Capability gaps, labs and competency assessment. |
| `ai-strategy-and-business-case` | Strategic options, BRD, ROI and roadmap. |
