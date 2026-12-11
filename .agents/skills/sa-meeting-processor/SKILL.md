---
name: sa-meeting-processor
description: "Extract requirements, decisions, changes and action items from customer meeting notes, transcripts or emails."
---
# Sa Meeting Processor

## Inputs
Meeting evidence, previous approved scope and decision log if available.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Extract business objective, actors, functional/nonfunctional requirements, volumes, systems, data, security, budget/timeline, owners and explicit exclusions. Cite source location or timestamp where available.
2. Compare against approved context; label new, changed, removed, contradictory and unchanged items. Never infer approval from discussion. Distinguish confirmed, proposed and unknown.
3. Log decisions and dependencies with responsible party and due date only if supplied; otherwise mark TBD. Prioritize discovery questions by scope/cost/risk impact.
4. Draft a change-impact map covering design, pricing, effort, acceptance and dependencies. Keep conflicting evidence visible; avoid silently merging versions.

## Deliverables
Meeting recap, requirements IDs, decision/change log, action register and questions; propose context patch.

## Quality gate
Every material requirement traceable; changes and disagreements explicit; no invented owners or deadlines.

## Example invocation
Use $sa-meeting-processor to compare the latest call against the approved scope.
