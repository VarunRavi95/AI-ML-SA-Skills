---
name: aws-architecture-design
description: "Design AWS architectures and data flows from approved requirements, including security, resilience and operations."
---
# Aws Architecture Design

## Inputs
Approved scope, service shortlist, verification matrix, workload, regions, RPO/RTO and data classification.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Map requirements to components; recommend one design and at most one meaningful alternative with cost/latency/quality and operational trade-offs.
2. Describe request, ingestion, processing, persistence, retrieval and response paths; include error paths, retries/idempotency, environment boundaries and third-party integrations.
3. Define identity, IAM, trust boundaries, network access, encryption, secrets, retention, monitoring, quotas and recovery. Calculate or mark unproven RPO/RTO and availability assumptions.
4. Produce editable diagram source (Mermaid or draw.io if requested/available) with labeled arrows and trust boundaries. Keep diagram and component inventory synchronized. Distinguish planned from verified services.
5. Identify PoC versus production responsibilities, unsupported features and decisions requiring approval.

## Deliverables
HLD, diagram source, component inventory, architecture decisions, deployment assumptions, risk register.

## Quality gate
Every critical requirement mapped; no orphan component; failure/security paths explicit; feasibility caveats visible.

## Example invocation
Use $aws-architecture-design on the approved requirements and provide an editable data-flow diagram.
