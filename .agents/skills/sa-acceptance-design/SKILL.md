---
name: sa-acceptance-design
description: "Create measurable success criteria, test cases and customer-run UAT for AI and cloud solutions."
---
# Sa Acceptance Design

## Inputs
Approved scope, user journeys, baseline data, risk, performance and quality targets.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Map each acceptance criterion to requirement ID, metric, measurement method, dataset/workload, threshold, owner and evidence. Separate proposed from customer-agreed thresholds.
2. Include functional and integration paths, access/security, errors, reliability, performance and AI quality when applicable. Test malformed inputs, adversarial prompts, tool authorization and approval/version behavior for agents.
3. Define dataset split, ground truth, human review rubric, repetitions, percentile/denominator and sample sizes; report confidence/limitations rather than treating tiny samples as statistically conclusive.
4. Give runnable test steps, expected output and pass/fail rule. Separate acceptance gate from exploratory evaluation and production SLO.
5. Produce UAT plan, defect disposition and sign-off ownership; flag prerequisites.

## Deliverables
Acceptance matrix, test cases, UAT checklist, evidence and sign-off plan.

## Quality gate
No vague accuracy claims; all thresholds measurable or TBD; exact evidence and owner recorded.

## Example invocation
Use $sa-acceptance-design to turn this PoC scope into five measurable success criteria and UAT tests.
