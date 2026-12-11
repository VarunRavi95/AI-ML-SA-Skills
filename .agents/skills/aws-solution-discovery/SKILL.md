---
name: aws-solution-discovery
description: "Draft a <=150-word problem statement, confirm cloud, obtain AWS service shortlist approval, then research verified AWS Machine Learning Blog posts."
---
# Aws Solution Discovery

## Inputs
Raw requirements, transcript, notes or attachment; prior approved cloud and service decisions.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Read the source and draft one problem statement of at most 150 words: affected users/system, challenge, impact, outcome, stated constraints. Count words. Ask a focused question only if missing information materially changes the statement.
2. If cloud is explicitly specified, retain it; otherwise ask which cloud. For non-AWS, do not force AWS; offer a cloud-appropriate path and stop this AWS-specific workflow.
3. For AWS, shortlist services with roles, requirement mapping, alternatives where material, and unresolved dependencies. Ask: **Do you approve this AWS service shortlist, or would you like to modify it?** Stop until explicit approval; revise and repeat if changed.
4. After approval, search the official AWS Machine Learning Blog using use case, architecture pattern and approved service names. Open each candidate and verify title, date, direct URL and services actually used. Rank up to ten verified posts, not ten mandatory matches. For each explain reusable elements, gaps and partial-match status. Identify strongest starting point and material updates requiring verification. If zero verified matches or browsing unavailable, say so explicitly. Do not invent posts.
5. On follow-up resume at the first outstanding step; do not repeat answered questions or treat an unapproved list as approved.

## Deliverables
Problem statement, cloud choice, shortlist with approval status, then ranked verified references; update canonical context only for confirmed decisions.

## Quality gate
<=150 words; explicit cloud confirmation when needed; no blog phase before shortlist approval; <=10 verified articles.

## Example invocation
Use $aws-solution-discovery on these meeting notes; start discovery.
