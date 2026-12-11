# Rapyder AI/ML SA Toolkit — setup and operating manual

**Version 0.2.0 | 11 December 2026 | Windows-first, Codex-first**

## 1. What this toolkit does

This library combines the `sa-orchestrator` coordinator with 25 specialist skills for presales, technical engineering, delivery, and SA leadership. A skill defines when to use a workflow, its inputs, procedure, output and quality gate. It is not a separate autonomous agent, nor does it grant AWS, GitHub, email or customer-system access. The files are reusable across compatible surfaces; actual permissions and available tools are determined by your environment.

Start with P0 to reduce recurring presales work, add P1 for engineering and research, and P2 for leadership. Installing all is possible, but explicit invocation keeps unrelated skills from adding context or work.

## 2. Choose where to install

| Surface | Recommended use | Location / behavior |
|---|---|---|
| Codex desktop/CLI, user scope | Daily work across different local customer projects | `$HOME/.agents/skills/` |
| Codex desktop/CLI, project scope | Team toolkit or version-specific project | `<project>/.agents/skills/` |
| ChatGPT Work | Document-heavy tasks and multi-step work with authorized connected files | Installed skills if your surface/workspace supports them; otherwise attach the relevant skill and ask to apply it |
| Standard ChatGPT | Quick question, review or short draft | Explicitly use an installed skill if available, or upload the particular SKILL.md as instructions for this chat |
| Dots | Ongoing monitoring and follow-ups | Separate ongoing workflows; do not assume Dots automatically load local Codex skills |

User-scope skills travel across local projects on the same user environment. Project-scope skills travel with that repository. Avoid duplicate copies of a skill in both scopes when possible, particularly if versions differ. User-local installation does not guarantee that a cloud session or another device can see it. For remote execution, include project-local skills in the authorized checkout.

## 3. Windows setup: recommended user-level installation

### Step 1 — Extract and inspect

Clone the private repository into a directory such as `C:\Users\<you>\Documents\rapyder-ai-ml-sa-toolkit`. Ensure Windows Explorer shows hidden folders, including `.agents`. Open PowerShell in that folder. Review `AGENTS.md`, `skill-index.json`, individual SKILL.md files and the two Python scripts before installation.

```powershell
cd "$HOME\Documents\rapyder-ai-ml-sa-toolkit"
Get-ChildItem -Force
Get-ChildItem .agents\skills -Directory
```

### Step 2 — Validate

Python 3.9+ is needed for the validation and optional calculators; the instruction-only skills do not need Python. On Windows, use the `py` launcher or replace `py -3` with your Python executable.

```powershell
py -3 scripts\validate.py
```

Expected output begins with `PASS: 26 skill manifests`. This check also covers routing and two calculator smoke tests.

### Step 3 — Install all or in phases

Recommended first:

```powershell
.\scripts\install-skills.ps1 -Scope User -Priority P0
```

Later:

```powershell
.\scripts\install-skills.ps1 -Scope User -Priority P1
.\scripts\install-skills.ps1 -Scope User -Priority P2
```

Or install all at once:

```powershell
.\scripts\install-skills.ps1 -Scope User -Priority All
```

The installer skips existing skill folders. This preserves your existing `aws-solution-discovery` if it is already in this destination. It does not inspect or modify older custom paths or your ChatGPT account. Check existing skill installations before adding a second copy. This repository includes the installed AWS discovery skill and its metadata. Compare versions before replacing an existing installation.

If execution policy blocks the reviewed local script, use manual copying below or, if permitted by company policy, temporarily change the policy for this PowerShell process only:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy RemoteSigned
```

Downloaded scripts may still be marked as remote. Do not disable organizational controls; use manual copying if necessary.

### Step 4 — Confirm discovery

```powershell
Get-ChildItem "$HOME\.agents\skills" -Directory
Get-Content "$HOME\.agents\skills\sa-meeting-processor\SKILL.md" -TotalCount 8
```

Open a new Codex session (desktop or CLI), select your project folder, and type `$sa-meeting-processor` or use the skill picker / `/skills` if available. Ask: `Use $sa-meeting-processor on these synthetic notes: 50 requests per month; AWS Mumbai proposed; customer has not approved the data source. Extract requirements, decisions and open questions.` Expected: distinguishes confirmed notes from proposed items, never assumes approval, and flags the data source. If the skill is not surfaced, inspect directory and metadata, restart session, and verify the environment is the local machine rather than a remote checkout.

### Manual install / macOS/Linux

Copy each entire skill directory (including scripts) from `.agents/skills` into the target. On Windows, this installs without overwriting existing folders:

```powershell
$dest = Join-Path $HOME '.agents/skills'
New-Item -ItemType Directory -Path $dest -Force | Out-Null
Get-ChildItem .agents/skills -Directory | ForEach-Object {
    $target = Join-Path $dest $_.Name
    if (-not (Test-Path $target)) { Copy-Item -LiteralPath $_.FullName -Destination $target -Recurse }
}
```

On macOS/Linux, from the toolkit checkout:

```bash
mkdir -p "$HOME/.agents/skills"
for d in .agents/skills/*; do
  name=$(basename "$d")
  if [ ! -e "$HOME/.agents/skills/$name" ]; then cp -R "$d" "$HOME/.agents/skills/$name"; fi
done
python3 scripts/validate.py
```

### Project-level alternative

Use this instead of global copies if you want a team repo to pin versions:

```powershell
.\scripts\install-skills.ps1 -Scope Project -ProjectPath 'C:\path\to\your-private-project' -Priority All
```

Review and merge the toolkit `AGENTS.md` into the project's existing `AGENTS.md`; never overwrite an existing file blindly. The installer copies skill folders only, not the shared context or workspace instructions.

## 4. Create a workspace for each opportunity

Keep the reusable toolkit separate from customer artifacts. Example:

```text
customer-projects/
  formulation-demo/
    AGENTS.md
    opportunity-context.json
    inputs/
    deliverables/
    evidence/
```

From the toolkit directory:

```powershell
$project = Join-Path $HOME 'Documents\customer-projects\formulation-demo'
New-Item -ItemType Directory -Path $project -Force | Out-Null
foreach ($folder in 'inputs','deliverables','evidence') {
  New-Item -ItemType Directory -Path (Join-Path $project $folder) -Force | Out-Null
}
if (-not (Test-Path (Join-Path $project 'AGENTS.md'))) { Copy-Item AGENTS.md $project }
if (-not (Test-Path (Join-Path $project 'opportunity-context.json'))) { Copy-Item templates\opportunity-context.json $project }
```

Select this folder in Codex. Put approved inputs in `inputs/`, current documents in `deliverables/` and verification sources/test evidence in `evidence/`. Use `opportunity-context.json` to record requirement IDs, scope version, decisions, pricing and assumptions; see `templates/context-guide.md`. It is a deliberately minimal single-file canonical context, not a database or automatic synchronization engine. The agent must be asked to update it, and human review remains essential. Never commit customer information to the reusable skills repository.

Example initial prompt:

> Use $sa-meeting-processor to review inputs/ and the existing opportunity-context.json. Propose a context update, cite the source of each requirement and highlight material unknowns. Do not mark proposed decisions approved. Stop before modifying files until I approve the patch.

After approval:

> Apply the approved context changes. Use $aws-solution-discovery to draft the problem statement and propose an AWS shortlist. Stop at the shortlist approval gate.

## 5. Skill catalog and when to use each

### P0 — Daily presales (10)

| Skill | Use when / output | Example |
|---|---|---|
| `aws-solution-discovery` | Draft a <=150-word problem statement, confirm cloud, obtain AWS service shortlist approval, then research verified AWS Machine Learning Blog posts. | Use $aws-solution-discovery on these meeting notes; start discovery. |
| `sa-meeting-processor` | Extract requirements, decisions, changes and action items from customer meeting notes, transcripts or emails. | Use $sa-meeting-processor to compare the latest call against the approved scope. |
| `aws-technical-validation` | Verify current AWS service capabilities, regions, quotas, model support, integrations and feasibility before commitment. | Use $aws-technical-validation to confirm the MCP authentication path in Mumbai. |
| `aws-architecture-design` | Design AWS architectures and data flows from approved requirements, including security, resilience and operations. | Use $aws-architecture-design on the approved requirements and provide an editable data-flow diagram. |
| `aws-cost-estimation` | Build traceable AWS workload sizing, calculator inputs, monthly cost models and sensitivity analysis. | Use $aws-cost-estimation for 50 runs/month across Dev, UAT and Prod. |
| `sa-solution-narrative` | Write customer-facing business background, problem statement, sequential solution and implementation overviews. | Use $sa-solution-narrative to write the solution and implementation overviews. |
| `sa-wbs-estimator` | Create implementation-aligned WBS, person-day estimates, dependencies, resources and milestone gates. | Use $sa-wbs-estimator for a four-week FDE engagement. |
| `sa-acceptance-design` | Create measurable success criteria, test cases and customer-run UAT for AI and cloud solutions. | Use $sa-acceptance-design to turn this PoC scope into five measurable success criteria and UAT tests. |
| `sa-sow-generator` | Assemble a customer-ready SoW from approved architecture, scope, pricing, WBS and acceptance criteria. | Use $sa-sow-generator to assemble the approved deliverables into the existing SoW template. |
| `sa-proposal-reviewer` | Pre-review AWS Partner Funding SoWs by default. Use `GENERAL` for a non-funding proposal review. | Use $sa-proposal-reviewer to reconcile this AWS-funded PoC SoW with the calculator export. |

### P1 — Technical engineering (9)

| Skill | Use when / output | Example |
|---|---|---|
| `genai-architecture-design` | Design RAG, agentic AI, Text-to-SQL, multimodal and conversational AI systems with explicit quality and cost trade-offs. | Use $genai-architecture-design to design a document RAG assistant with ACL filtering. |
| `agent-harness-design` | Design production-grade agent harnesses with identity, permissions, approvals, memory, reliability, evaluation and governance. | Use $agent-harness-design to review a multi-tenant internal agent platform. |
| `llm-inference-sizing` | Estimate LLM inference GPU memory, KV cache, token throughput, concurrency and economics with explicit benchmark limits. | Use $llm-inference-sizing for an on-prem 32B model with 8k context and concurrent users. |
| `mlops-architecture-design` | Design reproducible ML training, deployment, monitoring, model registry and governance workflows. | Use $mlops-architecture-design for a model training and deployment PoC. |
| `ai-evaluation-engineering` | Build reproducible AI evaluation datasets, rubrics, regression tests and safety/performance benchmarks. | Use $ai-evaluation-engineering to design a RAG and tool-use regression suite. |
| `create-architecture-diagram` | Create editable draw.io architecture diagrams and matching PNGs from an approved design. | Use $create-architecture-diagram on this approved AWS design with official AWS icons. Deliver one PNG per page. |
| `sa-demo-builder` | Build a reproducible customer demo with minimal scope, safe deployment, clear story and cost controls. | Use $sa-demo-builder to scaffold a demo for this approved agent workflow. |
| `ai-research-to-poc` | Translate research papers and emerging AI techniques into reproducible benchmarks, PoCs and customer opportunities. | Use $ai-research-to-poc to turn this inference optimization paper into a benchmark. |
| `sa-accelerator-packaging` | Package validated demos and PoCs as reusable, documented, deployable SA accelerators. | Use $sa-accelerator-packaging to turn the tested PoC into a reusable internal accelerator. |

### P2 — Leadership and strategy (6)

| Skill | Use when / output | Example |
|---|---|---|
| `sa-opportunity-qualification` | Qualify AI/ML opportunities by business value, technical feasibility, customer readiness and path to closure. | Use $sa-opportunity-qualification to evaluate whether to invest in a demo. |
| `sa-poc-to-production` | Plan PoC-to-production transition with hardening, operating model, production costs and verified value. | Use $sa-poc-to-production to turn the accepted PoC into a production scope. |
| `sa-delivery-handover` | Create a delivery handover covering approved scope, design commitments, evidence, dependencies and unresolved risks. | Use $sa-delivery-handover to prepare the delivery kickoff pack. |
| `sa-weekly-pipeline-review` | Review AI/ML SA pipeline, technical blockers, proposal/demo readiness, ownership and next actions. | Use $sa-weekly-pipeline-review on the latest opportunity tracker. |
| `sa-team-enablement` | Design hands-on technical enablement, assessments and reusable learning milestones for AI/ML SAs. | Use $sa-team-enablement to plan a team workshop on agent evaluation. |
| `ai-strategy-and-business-case` | Develop AI strategy, BRDs, leadership pitches, adoption roadmaps and evidence-based ROI models. | Use $ai-strategy-and-business-case to draft a BRD for an internal agentic platform. |

## 6. Daily operating playbooks

### A. New opportunity (presales)

1. Before/after discovery: use `$sa-meeting-processor`, then `$aws-solution-discovery` and `$sa-opportunity-qualification`. Confirm cloud, shortlist and material scope before proceeding. The discovery skill stops at its approval gate.
2. Architecture: use `$aws-technical-validation` and `$aws-architecture-design`. Add only the relevant specialist skill (GenAI, harness, inference or MLOps).
3. Commercials: use `$aws-cost-estimation`, `$sa-wbs-estimator` and `$sa-acceptance-design`. Provide the same workloads, components and environment counts. Review each estimate; don't confuse person-days and elapsed calendar time.
4. Proposal: use `$sa-solution-narrative`, `$sa-sow-generator` and `$sa-proposal-reviewer GENERAL`. Use the reviewer's default mode for a requested AWS Partner Funding pre-review. Review findings and approve before sending.
5. Handover: use `$sa-delivery-handover` and, after measured PoC evidence, `$sa-poc-to-production`.

### B. Customer change after SoW draft

> Use $sa-meeting-processor to compare the latest change with the approved context. The customer now wants the existing primary generation service to be replaced with a different one. Identify all affected architecture components, pricing items, WBS tasks, success criteria and dependencies. Preserve unrelated approved scope. Propose a context patch. After I approve, regenerate affected artifacts only and run $sa-proposal-reviewer GENERAL.

Check all documents, not just the SoW narrative. Preserve the old version for audit. Treat customer licensing/entitlement and authentication changes as material dependencies.

### C. Research to revenue

> Use $ai-research-to-poc on this paper. Select a customer-relevant baseline and one falsifiable hypothesis. Specify workload, metrics, reproducible commands, experiment budget and acceptance threshold. Do not launch paid compute. Then use $ai-evaluation-engineering to create the test suite. Clearly distinguish planned vs measured results.

After approval, build with `$sa-demo-builder`; once tested, use `$sa-accelerator-packaging`. Run `$sa-team-enablement` to transfer the implementation to other SAs. See `playbooks/research-to-revenue.md`.

### D. Weekly team lead review

> Use $sa-weekly-pipeline-review on the current authorized opportunity tracker. Identify technical blockers, upcoming milestones, demo and SoW quality issues, owners and next actions. Separate confirmed revenue from estimated pipeline and targets. Give me three prioritised escalation decisions and identify one reusable engineering opportunity per suitable team member.

Use `$sa-proposal-reviewer GENERAL` for non-funding proposal QA and `$ai-strategy-and-business-case` for leadership decisions. See `playbooks/team-lead.md`.

## 7. Using the two bundled calculators

They are optional standard-library Python scripts and do not call AWS or make purchases. After global installation, substitute `$HOME\.agents\skills` for `.agents\skills` in command paths.

### Linear cost arithmetic

Create a temporary `cost-input.json` with synthetic units/rates (not current AWS prices):

```json
{"currency":"USD","items":[{"name":"Example request charge","environment":"Dev","quantity":2000,"price_per_unit":2,"billing_unit_size":1000,"unit":"requests","source":"synthetic example only"}]}
```

```powershell
py -3 .agents\skills\aws-cost-estimation\scripts\usage_cost.py cost-input.json
```

Expected total: 4 USD. The script handles linear items only. Apply actual regional rates, tiers, shared free allowances and minimum charges outside the script with a documented calculation. It does not produce a live AWS calculator link.

### Inference memory arithmetic

```powershell
py -3 .agents\skills\llm-inference-sizing\scripts\inference_memory.py --parameters 7000000000 --weight-bits 16 --layers 32 --kv-heads 8 --head-dim 128 --kv-bits 16 --tokens 4096 --sequences 4 --reserve-gib 3
```

This is a hypothetical dense model configuration. Output is theoretical weight memory, unsharded KV memory and supplied reserve in GiB. It is not a real model specification, hardware recommendation or throughput prediction. Verify model architecture and actual runtime memory, quantization metadata, sharding and benchmark latency/throughput separately.

## 8. ChatGPT and Work setup

Codex local installation is the primary target of this repository. ChatGPT/Work skill installation and syncing vary by plan, product surface and workspace admin settings. As of 11 December 2026, the official Skills in ChatGPT article describes eligible Business, Enterprise, Healthcare and Edu access, with other product support varying. Do not assume a Plus account has a Skills upload option simply because Codex has skills.

If your ChatGPT surface exposes **Plugins → Skill(s) tab → Add → Upload from your computer**, prepare an individual ZIP from the skill folder, including its support files. Inspect and approve any upload/security review, then use that skill in a new chat or Work task. Upload one skill first to confirm acceptance; archive-format acceptance has not been tested in your account. If no upload option exists, use the Codex installation or attach the relevant `SKILL.md` to a ChatGPT/Work chat and explicitly ask it to follow the instructions; this is per-chat use, not permanent installation. Attach any needed local reference or script separately. Do not upload confidential customer documents unless policy permits.

Use ChatGPT for ad hoc reviews, Work for document assembly and multi-step authorized work, and Codex for local project files, structured context, scripts, reproducible engineering and version-controlled deliverables. Do not assume installation syncs across them. For ongoing Dots monitoring, give a narrow recurring workflow and permitted sources rather than trying to install this local toolkit into Dots.

## 9. Version control and team rollout

Use a branch and pull request to change reusable files. Update the skill index, routing catalogue and manual cases when you add or rename a skill. Run `python scripts/validate.py` before submitting changes. Keep customer files and live opportunity context in a separate authorized workspace.

For a three-SA pilot, assign a skill owner, reviewer and test fixture per P0 skill. Run 3–5 real or sanitized cases per skill, track preparation time, correction rate, missed dependencies and quality gate pass rate. Compare against the manual baseline. Start with four highest-use skills: meeting processor, technical validation, cost estimation and proposal reviewer. Add the rest as reliability is established. The toolkit includes one initial manual case per skill, not a completed evaluation suite.

## 10. Maintenance, updates and troubleshooting

- Keep names stable; version behavior changes in `CHANGELOG.md`. Use short trigger descriptions and avoid loading every skill for each task.
- To update, review diffs first. The PowerShell installer skips existing copies unless `-Replace` is supplied; `-Replace` backs up existing folders outside the skill discovery directory. Avoid replacing your original discovery skill unless you have explicitly reviewed it. For individual updates, manually back up and replace only the relevant folder.
- If duplicate skills appear, compare user and project locations, remove or relocate duplicate copies after backup, then start a new session.
- If output is inconsistent, explicitly invoke the skill, provide the correct scope version and inputs, and run the matching evaluation case. If live AWS verification is unavailable, the output must be marked unverified.
- If scripts fail, verify Python 3.9+, paths and JSON schema; do not fabricate results. Use a scratch project to test installer behavior before replacing existing copies.
- Roll back by restoring backed-up skill folders after removing the newer copy; never delete unrelated skills. Use Git history for the reusable repository.

## 11. Official references (checked 11 December 2026)

- Codex skill authoring and discovery: https://learn.chatgpt.com/docs/build-skills
- Skill format and creation: https://developers.openai.com/plugins/build/skills
- Testing skills: https://developers.openai.com/blog/eval-skills
- Concise skill descriptions: https://developers.openai.com/blog/rethinking-skills-and-prompts-for-gpt-6-astra
- ChatGPT skills availability and upload: https://help.openai.com/en/articles/20001066-skills-in-chatgpt

## 12. Release limitations

Static validation covers the skill manifests, routing, templates, and two synthetic calculator tests. Run the [manual evaluation cases](evals/README.md) in a scratch Codex project to assess live routing and approval behavior. The SoW skill uses a generic fallback when no approved document template is available.
