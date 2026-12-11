---
name: aws-technical-validation
description: "Verify current AWS service capabilities, regions, quotas, model support, integrations and feasibility before commitment."
---
# Aws Technical Validation

## Inputs
Candidate services, target region/account, required integrations, workload and constraints.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Convert requirements into checkable claims: feature, API/interface, region, quota, authentication, network, data residency, model ID, pricing/entitlement when relevant.
2. Search primary AWS documentation, official pricing and service/region tables; open sources and record access date, exact URL and evidence. Treat blogs as patterns, not proof of current support.
3. Mark verified, conditional, unsupported or unverified; distinguish account-specific limits and requestable quotas. Do not assume cross-region inference or IAM federation is permitted.
4. For blockers provide one feasible alternative and a practical validation spike with pass criteria. Flag cost/security/latency differences.

## Deliverables
Verification matrix with claim, status, source/date, dependency, alternative and next test.

## Quality gate
All material claims sourced or explicitly unverified; no made-up availability, prices, quotas or integrations.

## Example invocation
Use $aws-technical-validation to confirm the MCP authentication path in Mumbai.
