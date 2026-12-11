---
name: sa-proposal-reviewer
description: "Independently audit proposal, diagrams, pricing, WBS and acceptance for stale scope and technical/commercial contradictions."
---
# Sa Proposal Reviewer

## Inputs
Latest approved context plus proposal, diagram, estimates, WBS and test artifacts.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Read actual artifacts, not summaries when accessible. Build a requirement-to-component-to-cost-to-task-to-test matrix; identify gaps and conflicting versions.
2. Check removed/renamed services, auth, environment count, data licensing, networking, RPO/RTO, model path, fixed costs, token/tool assumptions, effort arithmetic, approval conditions and external dependencies.
3. Assign severity: blocker (cannot commit), high (material risk), medium (clarity/quality), low (editorial). Quote section/file location and recommend exact corrective action.
4. Distinguish evidence from inference. Do not silently rewrite approved artifacts; propose patches, then apply only if asked and re-check impacted artifacts.
5. Give release recommendation: ready, ready with conditions, or not ready. Require SA approval before customer submission.

## Deliverables
Prioritized findings, traceability matrix, correction list, release recommendation.

## Quality gate
All available artifacts reviewed; missing artifacts listed; concrete location and resolution for each finding.

## Example invocation
Use $sa-proposal-reviewer to find stale Bedrock references after switching generation to Quick.
