---
name: sa-sow-generator
description: "Assemble a customer-ready SoW from approved architecture, scope, pricing, WBS and acceptance criteria."
---
# Sa Sow Generator

## Inputs
Approved deliverables, customer template if available, canonical context and prior version.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Inventory inputs and approval status; do not invent commercial terms or legal commitments. Mark draft if any required artifact is unapproved.
2. Use customer template first; otherwise use sections: background, problem, solution, implementation, in/out scope, deliverables, WBS, milestones, testing, acceptance, assumptions, dependencies, commercial references and exclusions.
3. Preserve versioned approved content and revise only impacted sections; show change log. Keep customer-owned tasks separate from supplier responsibilities.
4. Reconcile service inventory, environment coverage, workload, pricing, milestones, tests and scope. Use `$sa-proposal-reviewer GENERAL` for general release QA, or the reviewer's default mode for a requested AWS Partner Funding pre-review. Keep submission pending approval.
5. Output Markdown or requested editable document using available artifact tools. Keep internal risks/negotiation notes separate.

## Deliverables
Draft SoW, change log, approval status, unresolved items and internal review checklist.

## Quality gate
All commitments trace to agreed scope; no fabricated legal terms/prices; no submission without user instruction.

## Example invocation
Use $sa-sow-generator to assemble the approved deliverables into the existing SoW template.
