---
name: sa-wbs-estimator
description: "Create implementation-aligned WBS, person-day estimates, dependencies, resources and milestone gates."
---
# Sa Wbs Estimator

## Inputs
Architecture, scope, environments, customer dependencies, team capacity and timeline.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Decompose into work packages with ID, task, concrete output, responsible role, predecessor, effort range and completion condition. Cover setup, integration, security, data, app, evaluation, monitoring, deployment, UAT and handover only if in scope.
2. Distinguish effort (person-days) from elapsed schedule; model parallel work and capacity. Separate presales demo from delivery PoC/production execution and presales oversight.
3. Include entry criteria, customer inputs, dependencies, assumptions and contingency explicitly. Identify critical path and infeasible dates rather than padding or compressing silently.
4. Align each task with requirement and deliverable; total deterministic arithmetic; reconcile all environments and review gates. Do not estimate unsupported tasks as zero.

## Deliverables
WBS table, effort total/range, indicative schedule, milestones and dependencies.

## Quality gate
Task sum and staffing reconcile; each milestone has exit evidence; unknowns documented.

## Example invocation
Use $sa-wbs-estimator for a four-week FDE engagement.
