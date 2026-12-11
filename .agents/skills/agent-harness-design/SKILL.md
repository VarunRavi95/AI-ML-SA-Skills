---
name: agent-harness-design
description: "Design production-grade agent harnesses with identity, permissions, approvals, memory, reliability, evaluation and governance."
---
# Agent Harness Design

## Inputs
Agent roles, tool inventory, trust model, workflows, tenant boundaries, business outcomes.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Separate model, orchestration, runtime, tool gateway, identity, policy, state/memory, evaluation and control plane. Identify deterministic steps versus model decisions.
2. Define user/service identity propagation, per-tool scopes, tenant isolation, credential vault, input/output schemas and policy enforcement outside model. Treat tool outputs and retrieved data as untrusted.
3. Classify tool side effects; require human approval for sensitive/irreversible operations with exact action/payload/version binding; implement idempotency, retries, timeouts, checkpointing and safe recovery.
4. Define memory lifetimes, isolation, consent/deletion, provenance, context budget, routing, quotas, spend/iteration limits and circuit breakers.
5. Design audit/traces, offline replay with redaction, eval datasets, regression gates, monitoring, incident response, release versioning and rollback. Define outcome and cost-per-success metrics.
6. Provide incremental rollout and threat/failure tests. Verify platform capabilities and separate native from custom controls.

## Deliverables
Harness architecture, control matrix, tool contract, lifecycle, threat model, rollout and acceptance tests.

## Quality gate
Unauthorized tools denied; approval bound to version; bounded execution; reproducible evaluation and auditable traces.

## Example invocation
Use $agent-harness-design to review a multi-tenant internal agent platform.
