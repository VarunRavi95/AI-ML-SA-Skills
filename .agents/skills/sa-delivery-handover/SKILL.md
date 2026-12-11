---
name: sa-delivery-handover
description: "Create a delivery handover covering approved scope, design commitments, evidence, dependencies and unresolved risks."
---
# Sa Delivery Handover

## Inputs
Signed/approved SoW if available, context, diagram, WBS, pricing, UAT, customer contacts/owners.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Identify authoritative versions and acceptance/sign-off status. Summarize objectives, scope, exclusions, requirements, architecture and design decisions with rationale.
2. Map each deliverable to implementation owner, WBS, prerequisites and acceptance. Distinguish presales oversight from delivery execution and customer ownership.
3. Include environment/access requirements without secrets, data/licensing constraints, test evidence, estimates, known defects and open decisions.
4. Record customer commitments verbatim or linked where possible; do not invent commitments or transfer private material outside approved workspace.
5. Create kickoff agenda, first milestone entry checklist and escalation path; request explicit handover acceptance.

## Deliverables
Handover brief, artifact index, RACI-style responsibilities, open items and kickoff checklist.

## Quality gate
Every commitment traceable; unresolved risks visible; owner/approval status explicit.

## Example invocation
Use $sa-delivery-handover to prepare the delivery kickoff pack.
