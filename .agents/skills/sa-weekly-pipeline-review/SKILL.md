---
name: sa-weekly-pipeline-review
description: "Review AI/ML SA pipeline, technical blockers, proposal/demo readiness, ownership and next actions."
---
# Sa Weekly Pipeline Review

## Inputs
Current opportunity list, dates, stage, owner, revenue estimates if supplied, blockers, demo/SoW status.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Review only supplied or authorized pipeline data; deduplicate and identify stale entries, missing next actions and conflicting dates.
2. Group by owner/stage and technical readiness; surface high-impact blockers, customer dependencies, proposal quality, upcoming milestones and escalation needs.
3. Separate confirmed revenue from pipeline estimates and targets; do not invent probabilities. Sum only comparable currency/time period values.
4. For each priority opportunity assign proposed next action, accountable owner (if known), deadline or TBD and required evidence. Balance BAU and reusable research work.
5. Summarize team progress, demo/accelerator readiness and agent adoption metrics (live, real workflow usage, cost/success, verified value) if measured.

## Deliverables
Weekly scorecard, priority actions, escalations and decisions needed.

## Quality gate
No invented metrics; stale data labeled; next action and owner/TBD for priorities.

## Example invocation
Use $sa-weekly-pipeline-review on the latest opportunity tracker.
