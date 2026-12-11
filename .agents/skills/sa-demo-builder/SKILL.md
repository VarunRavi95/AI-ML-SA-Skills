---
name: sa-demo-builder
description: "Build a reproducible customer demo with minimal scope, safe deployment, clear story and cost controls."
---
# Sa Demo Builder

## Inputs
Use case, demo audience, desired flow, approved environment, budget, data and access.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Define one demo outcome, happy path, failure path and explicit non-goals. Prefer synthetic or authorized data; avoid customer secrets in code/logs.
2. Choose smallest deployable stack and create modular runnable code, config example, dependency lock/pin, README and setup/teardown commands. Never deploy billable infrastructure without explicit approval.
3. Implement validation, least privilege, error handling, safe defaults, logs and bounded cost; use mocks for unavailable integrations and label them visibly.
4. Run local tests where possible; report actual versus unexecuted tests. Provide demo script, expected output, known limits, cleanup and estimated cost based on verified inputs.
5. Identify next PoC milestone and reusable components.

## Deliverables
Demo repo/code, setup/teardown, tests, walkthrough, cost and known limitations.

## Quality gate
Another SA can reproduce; mock/live paths explicit; no secrets or uncontrolled deployment.

## Example invocation
Use $sa-demo-builder to scaffold a demo for this approved agent workflow.
