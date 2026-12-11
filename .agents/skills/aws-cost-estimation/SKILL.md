---
name: aws-cost-estimation
description: "Build traceable AWS workload sizing, calculator inputs, monthly cost models and sensitivity analysis."
---
# Aws Cost Estimation

## Inputs
Workload, architecture inventory, environments, target region, currency, current price evidence.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Model units per user/workflow: requests, model calls, input/output/cache tokens separately, retrievals, tool calls, runtime, storage, traffic, logs and concurrency. Distinguish average and peak.
2. Calculate usage per environment; never assume Dev/UAT equal Prod. Apply shared allowances once at the correct account scope. Include fixed charges, minimum capacity, storage and transfers; identify taxes/discounts/exclusions.
3. Verify price and unit on current official AWS price pages or Pricing Calculator. Record date, region, currency, tier, billing unit and source. For unsupported calculator services use a labeled separate line item rather than an undisclosed proxy.
4. Use the bundled usage_cost.py for reproducible arithmetic on linear priced items. Handle tiers, minimums and free allowances explicitly before using it; never pretend it covers those automatically.
5. Produce low/base/high assumptions, cost per successful outcome where measured, calculator entry mapping and reconciliation. Only claim calculator link created if actually created and opened.

## Deliverables
Workload model, per-environment service quantity and cost table, calculator inputs, assumptions and sensitivities.

## Quality gate
Units consistent, totals reproducible, no double-counted allowances; missing prices flagged, not zeroed.

## Example invocation
Use $aws-cost-estimation for 50 runs/month across Dev, UAT and Prod.
