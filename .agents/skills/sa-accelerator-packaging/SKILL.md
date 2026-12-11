---
name: sa-accelerator-packaging
description: "Package validated demos and PoCs as reusable, documented, deployable SA accelerators."
---
# Sa Accelerator Packaging

## Inputs
Working implementation, benchmark evidence, use-case fit, licensing and deployment permissions.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Extract reusable core and separate customer-specific data, secrets, business rules and integrations. Verify licenses and redistribution rights.
2. Define interface/config, default safe deployment, extension points, dependency pins, IaC or setup, test fixtures and teardown.
3. Include architecture, demo guide, known limitations, cost model, security controls, evaluation and customer qualification checklist.
4. Validate in clean environment when available; record actual test status, version and compatibility. Publish only with explicit permission; keep internal artifacts private.
5. Define owner, maintenance/release process, adoption metric and opportunity mapping.

## Deliverables
Versioned accelerator package, README, deployment guide, tests and sales enablement notes.

## Quality gate
No customer data or secrets; clean install evidence or explicit gap; ownership and limitations recorded.

## Example invocation
Use $sa-accelerator-packaging to turn the tested PoC into a reusable internal accelerator.
