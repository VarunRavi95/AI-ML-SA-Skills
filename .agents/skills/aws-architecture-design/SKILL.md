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
4. Maintain a component inventory and directed flow list with stable IDs, endpoints, protocols, trust boundaries, and feasibility evidence. If draw.io is requested, hand that specification and its approval evidence to `create-architecture-diagram` after the design is approved. Use Mermaid for other diagram deliverables when requested or when no format is specified, and keep it synchronized with the inventory.
5. Identify PoC versus production responsibilities, unsupported features and decisions requiring approval.

## Deliverables
HLD, component and flow inventory, architecture decisions, deployment assumptions, and risk register. Include the requested diagram format through the applicable workflow when its prerequisites are met.

## Quality gate
Every critical requirement mapped; no orphan component; failure/security paths explicit; feasibility caveats visible.

## Example invocation
Use $aws-architecture-design on the approved requirements and provide an editable data-flow diagram.
