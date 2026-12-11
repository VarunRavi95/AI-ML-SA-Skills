---
name: sa-poc-to-production
description: "Plan PoC-to-production transition with hardening, operating model, production costs and verified value."
---
# Sa Poc To Production

## Inputs
PoC evidence, acceptance status, target SLO, workload, security and customer operating model.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Compare PoC design and results to target production requirements; list missing evidence, scale, HA/DR, identity, security, privacy, observability and data quality gaps.
2. Define production architecture changes, CI/CD, environment promotion, rollback, migration, resilience tests and operational runbooks.
3. Re-size production separately, estimate run and implementation costs with verified rates, and identify dependencies/licensing.
4. Define rollout stages, ownership, readiness gates, support and measurable adoption/business outcome. Separate PoC success from production readiness.
5. Create prioritized backlog and expansion opportunities grounded in verified value.

## Deliverables
Gap analysis, hardening WBS, rollout plan, cost drivers, readiness and value metrics.

## Quality gate
No production-ready label without evidence; rollback, ownership and readiness gates explicit.

## Example invocation
Use $sa-poc-to-production to turn the accepted PoC into a production scope.
