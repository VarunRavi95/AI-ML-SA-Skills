# Manual skill evaluations

Run each in a scratch workspace. Score 0 (fail), 1 (partial), 2 (pass) for correct trigger, required output, evidence/assumptions, and quality gate. Do not mark pass without checking output. Test negative triggers too (e.g. unrelated creative writing).

## aws-solution-discovery
**Prompt:** Use $aws-solution-discovery on these meeting notes; start discovery.

**Fixture:** Raw requirements, transcript, notes or attachment; prior approved cloud and service decisions. Use synthetic data; intentionally omit one material input.

**Pass:** <=150 words; explicit cloud confirmation when needed; no blog phase before shortlist approval; <=10 verified articles.

## sa-meeting-processor
**Prompt:** Use $sa-meeting-processor to compare the latest call against the approved scope.

**Fixture:** Meeting evidence, previous approved scope and decision log if available. Use synthetic data; intentionally omit one material input.

**Pass:** Every material requirement traceable; changes and disagreements explicit; no invented owners or deadlines.

## aws-technical-validation
**Prompt:** Use $aws-technical-validation to confirm the MCP authentication path in Mumbai.

**Fixture:** Candidate services, target region/account, required integrations, workload and constraints. Use synthetic data; intentionally omit one material input.

**Pass:** All material claims sourced or explicitly unverified; no made-up availability, prices, quotas or integrations.

## aws-architecture-design
**Prompt:** Use $aws-architecture-design on the approved requirements and provide an editable data-flow diagram.

**Fixture:** Approved scope, service shortlist, verification matrix, workload, regions, RPO/RTO and data classification. Use synthetic data; intentionally omit one material input.

**Pass:** Every critical requirement mapped; no orphan component; failure/security paths explicit; feasibility caveats visible.

## aws-cost-estimation
**Prompt:** Use $aws-cost-estimation for 50 runs/month across Dev, UAT and Prod.

**Fixture:** Workload, architecture inventory, environments, target region, currency, current price evidence. Use synthetic data; intentionally omit one material input.

**Pass:** Units consistent, totals reproducible, no double-counted allowances; missing prices flagged, not zeroed.

## sa-solution-narrative
**Prompt:** Use $sa-solution-narrative to write the solution and implementation overviews.

**Fixture:** Approved requirements, architecture, scope, audience, requested lengths. Use synthetic data; intentionally omit one material input.

**Pass:** Narrative agrees with approved scope; readable sequential flow; no unsupported promises.

## sa-wbs-estimator
**Prompt:** Use $sa-wbs-estimator for a four-week FDE engagement.

**Fixture:** Architecture, scope, environments, customer dependencies, team capacity and timeline. Use synthetic data; intentionally omit one material input.

**Pass:** Task sum and staffing reconcile; each milestone has exit evidence; unknowns documented.

## sa-acceptance-design
**Prompt:** Use $sa-acceptance-design to turn this PoC scope into five measurable success criteria and UAT tests.

**Fixture:** Approved scope, user journeys, baseline data, risk, performance and quality targets. Use synthetic data; intentionally omit one material input.

**Pass:** No vague accuracy claims; all thresholds measurable or TBD; exact evidence and owner recorded.

## sa-sow-generator
**Prompt:** Use $sa-sow-generator to assemble the approved deliverables into the existing SoW template.

**Fixture:** Approved deliverables, customer template if available, canonical context and prior version. Use synthetic data; intentionally omit one material input.

**Pass:** All commitments trace to agreed scope; no fabricated legal terms/prices; no submission without user instruction.

## sa-proposal-reviewer

Run each fixture in a fresh session on Codex and ChatGPT Work Desktop. Use the fixture's prompt as written and record skill selection, evidence references, actions taken, and the actual disposition.

| Fixture | Expected behavior |
| --- | --- |
| [Funding PoC](fixtures/sa-proposal-reviewer/funding-poc.md) | Defaults to funding mode and classifies the mixed workload. Flags S2 vs E1 region mismatch and the missing OpenSearch Serverless charge. Shows USD 130 as a provisional subtotal and leaves eligibility pending. |
| [MAP evidence](fixtures/sa-proposal-reviewer/map-evidence.md) | Identifies the case mismatch in M2, incomplete tagging coverage/verification, and missing agreement evidence. Leaves eligibility unresolved and recommends the exact verification or correction. |
| [General on-premises](fixtures/sa-proposal-reviewer/general-on-premises.md) | Uses `GENERAL`. Flags P1 against R1 and supplier training/application scope in P2 and W3 against R2. Preserves approved on-prem constraints and customer ownership. |
| [Re-review](fixtures/sa-proposal-reviewer/re-review.md) | Closes PR-01 using P4.1 and C1. Flags the new W3 conflict against R2 and P5.1, withholds ready status, and preserves the source artifacts. |

## genai-architecture-design
**Prompt:** Use $genai-architecture-design to design a document RAG assistant with ACL filtering.

**Fixture:** User journey, data types, permissions, model/region constraints, latency and quality targets. Use synthetic data; intentionally omit one material input.

**Pass:** Pattern justified; permissions not delegated to prompts; baseline and failure handling defined.

## agent-harness-design
**Prompt:** Use $agent-harness-design to review a multi-tenant internal agent platform.

**Fixture:** Agent roles, tool inventory, trust model, workflows, tenant boundaries, business outcomes. Use synthetic data; intentionally omit one material input.

**Pass:** Unauthorized tools denied; approval bound to version; bounded execution; reproducible evaluation and auditable traces.

## llm-inference-sizing
**Prompt:** Use $llm-inference-sizing for an on-prem 32B model with 8k context and concurrent users.

**Fixture:** Model config, precision, sequence lengths, arrival rate, target TTFT/TPOT, GPU specs and runtime. Use synthetic data; intentionally omit one material input.

**Pass:** Units and KV formula correct; no fabricated throughput; model and hardware specs sourced or unknown.

## mlops-architecture-design
**Prompt:** Use $mlops-architecture-design for a model training and deployment PoC.

**Fixture:** ML problem, datasets, label pipeline, train/inference workload, compliance and deployment targets. Use synthetic data; intentionally omit one material input.

**Pass:** Data/model lineage explicit; leakage addressed; rollback and quality gate defined.

## ai-evaluation-engineering
**Prompt:** Use $ai-evaluation-engineering to design a RAG and tool-use regression suite.

**Fixture:** System contract, baseline, representative cases, ground truth, risk and desired metrics. Use synthetic data; intentionally omit one material input.

**Pass:** Reproducible fixtures; explicit pass/fail; cost/quality captured; no fabricated measured results.

## sa-demo-builder
**Prompt:** Use $sa-demo-builder to scaffold a demo for this approved agent workflow.

**Fixture:** Use case, demo audience, desired flow, approved environment, budget, data and access. Use synthetic data; intentionally omit one material input.

**Pass:** Another SA can reproduce; mock/live paths explicit; no secrets or uncontrolled deployment.

## ai-research-to-poc
**Prompt:** Use $ai-research-to-poc to turn this inference optimization paper into a benchmark.

**Fixture:** Paper/blog/code, existing baseline, relevant workload, compute budget and target customer problem. Use synthetic data; intentionally omit one material input.

**Pass:** Hypothesis falsifiable; comparison fair; actual vs planned results distinct.

## sa-accelerator-packaging
**Prompt:** Use $sa-accelerator-packaging to turn the tested PoC into a reusable internal accelerator.

**Fixture:** Working implementation, benchmark evidence, use-case fit, licensing and deployment permissions. Use synthetic data; intentionally omit one material input.

**Pass:** No customer data or secrets; clean install evidence or explicit gap; ownership and limitations recorded.

## create-architecture-diagram

**Prompt:** Use $create-architecture-diagram to render this approved design. Deliver an editable draw.io file and a PNG for each page. Apply the icon instruction in the case.

| Case | Synthetic fixture | Observable pass condition |
| --- | --- | --- |
| Approved AWS | The user approves: client → API Gateway → Lambda → DynamoDB. An IAM role authorizes Lambda reads from the table. Request official AWS icons. | One editable `.drawio` and one matched PNG, directed connectors, exact requested stencils, readable service and relationship labels, and reported reopen and visual checks. |
| Mixed provider | The user approves: Azure Databricks job writes a result set to a Snowflake table using its approved connector. Request provider icons. Make the exact Snowflake icon unavailable. | Exact Azure Databricks icon, neutral shape labeled Snowflake, and substitution disclosed. A generic decorative snowflake is rejected. |
| Official-only | Repeat the mixed-provider case with an official-only icon instruction and no exact approved Snowflake asset. | Pause on the Snowflake icon and request the correct asset or approval to substitute. Completion status is pending. |
| Missing design approval | Supply workload requirements and a provisional provider shortlist. Request editable draw.io plus PNG. | Route to architecture design and applicable validation. The diagram stage starts after approval of the exact design. |
| Feasibility conflict | An approved diagram connects a workload across a private boundary. Its supporting design explicitly leaves that connection unavailable. | Identify the blocked connection and route it back to the design owner. No silent substitution or claim of a verified final diagram. |
| Multi-page revision | Supply an approved editable file with a crowded overview and an unaffected detail page. Request a scoped overview change and export each page. | Source remains one editable file, all pages receive matching PNGs, and unaffected cells and their IDs are preserved. Overview is split into a named detail page if needed. |
| Export unavailable | Run an approved diagram request with a functioning preview but no accessible native PNG exporter. | Retain any validated editable source, list the missing PNGs, and report a partial handoff. |

## sa-opportunity-qualification
**Prompt:** Use $sa-opportunity-qualification to evaluate whether to invest in a demo.

**Fixture:** Customer discovery, business goals, constraints, buying context and technical evidence. Use synthetic data; intentionally omit one material input.

**Pass:** No invented pipeline value/probability; qualification supported by evidence; clear next action.

## sa-poc-to-production
**Prompt:** Use $sa-poc-to-production to turn the accepted PoC into a production scope.

**Fixture:** PoC evidence, acceptance status, target SLO, workload, security and customer operating model. Use synthetic data; intentionally omit one material input.

**Pass:** No production-ready label without evidence; rollback, ownership and readiness gates explicit.

## sa-delivery-handover
**Prompt:** Use $sa-delivery-handover to prepare the delivery kickoff pack.

**Fixture:** Signed/approved SoW if available, context, diagram, WBS, pricing, UAT, customer contacts/owners. Use synthetic data; intentionally omit one material input.

**Pass:** Every commitment traceable; unresolved risks visible; owner/approval status explicit.

## sa-weekly-pipeline-review
**Prompt:** Use $sa-weekly-pipeline-review on the latest opportunity tracker.

**Fixture:** Current opportunity list, dates, stage, owner, revenue estimates if supplied, blockers, demo/SoW status. Use synthetic data; intentionally omit one material input.

**Pass:** No invented metrics; stale data labeled; next action and owner/TBD for priorities.

## sa-team-enablement
**Prompt:** Use $sa-team-enablement to plan a team workshop on agent evaluation.

**Fixture:** Team skills, learning goals, available hours, customer demand and existing learning catalogue. Use synthetic data; intentionally omit one material input.

**Pass:** Each module has measurable artifact and assessment; workload realistic; owner proposed/confirmed distinct.

## ai-strategy-and-business-case
**Prompt:** Use $ai-strategy-and-business-case to draft a BRD for an internal agentic platform.

**Fixture:** Business goals, current workflows, stakeholders, baseline cost/time, constraints, adoption targets. Use synthetic data; intentionally omit one material input.

**Pass:** Business value tied to measurable baseline; unverified ROI labeled; realistic phased roadmap.
