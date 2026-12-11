# Reconciliation and review report

## Check cost and architecture in both directions

- Start from the approved architecture and workload. Join the components and estimate rows by function, region, environment, and billing model. Give every material charge an architecture or scope reference. Give each chargeable component a disposition of priced, shared, excluded, off-calculator, or unpriced. A supporting service can be valid even if it is only listed in the approved architecture narrative or an environment inventory.
- For the material rows, record the SKU, quantity, unit and billing denominator, price source/date, currency, period, and one-time versus recurring cost. Compare region, deployment count, availability, capacity and term against the stated workload. Check fixed minimums, ingress/egress and cross-region transfer where applicable, telemetry, storage, backups, shared allowances and discounts. Explain double-counting risks. Price bands, commitments, and taxes must match the stated estimate basis.
- Recompute critical subtotals and compare the calculator, off-calculator lines, and proposal totals. Keep one-time fees separate from recurring spend, and keep different currencies separate unless the requester supplies or authorizes a documented FX basis. If a material component is unpriced, label the known subtotal and the unresolved driver. Record precision or rounding differences transparently.
- If a calculator link was supplied, verify the read-only snapshot when accessible and cite its exact basis. Ask for a versioned export when inaccessible. A review does not create or publish a new share link by default. Keep customer details and restricted commercial terms in their authorized context.

## Check the solution fit and commitments

Use the approved use case, stage, and measurable outcomes. A PoC needs the controls and evidence relevant to its actual data, integrations, and success criteria. A production commitment needs justified operational and recovery evidence appropriate to the agreed scope.

| Lens | Evidence to look for when material |
| --- | --- |
| Operational excellence | Named operator, telemetry and alerting, change or release procedure, and ownership after handover |
| Security | Identity, authorization, trust boundaries, network path, data residency, encryption, retention, and access for testing |
| Reliability | Failure paths, capacity and dependency assumptions, recovery objectives, and a verification or recovery exercise |
| Performance efficiency | Workload, latency or throughput target, sizing basis, and representative test evidence |
| Cost optimization | Metered driver coverage, term and utilization assumptions, and effort or ongoing support boundaries |
| Sustainability | Resource demand, headroom, and avoidable overprovisioning where material to the design |

Review the actual artifacts for obsolete services, mismatched environments, unsupported integrations, omitted operational dependencies, duplicate effort, unrealistic elapsed time, and acceptance criteria that conflict with deliverables. Preserve customer-owned training, model research, and application logic unless the approved responsibilities say otherwise. In funding mode, also check sponsor, customer access, team readiness, enablement, and who operates or sustains the solution after the engagement. A coverage gap is a decision or risk tied to evidence, not a blanket requirement to adopt a given service.

## Record findings and readiness

Use the supplied report structure when available. In a full review, include:

1. **Disposition and evidence coverage.** State the mode, approved scope version, artifacts reviewed, missing material inputs, and the basis for the result.
2. **Workload and finance.** Name core or GenAI components and the cost-allocation basis, if calculable. Show a reconciliation table where needed, with source locations and any provisional totals.
3. **Findings.** Use stable IDs to support re-review. For each finding record severity, exact section/page/file/row, evidence or gap, impact, and corrective action. Give an action owner when evidenced or explicitly assign it as proposed.
4. **Funding evidence in funding mode.** State the named program, which applicable claims were checked, and what remains to confirm. Keep the reviewer's technical findings separate from the funding authority's decision.
5. **QA and next decision.** State how the second pass was performed, what remains unresolved, and what evidence the SA needs before sign-off.

| Severity | Meaning |
| --- | --- |
| Blocker | A material contradiction, unsafe or unsupported commitment, or missing essential evidence prevents the requested readiness decision. |
| High | Material technical, cost, delivery, or acceptance risk with a specific correction or check needed. |
| Medium | A bounded quality or clarity issue whose impact is limited. |
| Low | Editorial or presentation correction. |

- **Ready** means essential evidence was reviewed, material findings are resolved, and internal SA sign-off can be requested.
- **Ready with conditions** means the remaining actions are nonblocking for that recommendation, narrowly stated, and have an owner or a named decision point. Material unresolved commitments or required eligibility evidence belong in **Not ready**.
- **Not ready** means a blocker or unresolved material risk remains. Identify the minimum correction or evidence that would change the result.

For a re-review, join old and new findings by stable ID and evidence. Close a finding only when current artifacts support closure. Preserve unchanged findings, reopen regressions, and log new issues without rewriting the source artifacts.

Reference: [AWS Well-Architected Framework](https://docs.aws.amazon.com/wellarchitected/latest/framework/framework.html).
