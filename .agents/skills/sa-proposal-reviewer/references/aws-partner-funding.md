# AWS Partner Funding pre-review

Use this reference in the default funding mode. Treat it as a review of submission readiness for the SA, partner, and customer. AWS or the authorized funding decision-maker determines eligibility and approval.

## Gather the program evidence

- Record the named program and request type, requested amount and currency if supplied, engagement scope and dates, sponsor, expected outcomes, and forecast or calculator version. Keep requested funding, estimated AWS spend, and partner or delivery fees as separate figures.
- Check the current, applicable program guide or the customer's governing agreement. Record the version/date and applicable scope. Public guidance can support general requirements and terminology. Agreement-specific caps, eligibility, credit amounts, dates, and evidence require the actual governing terms or confirmation from the partner funding owner.
- If the program or terms are unavailable, mark the eligibility review pending and identify the exact missing evidence. Continue cross-artifact checks. Do not calculate an entitlement from a calculator total or use historical caps or typical durations as eligibility rules.

## Apply the relevant pathway

| Request | What to check |
| --- | --- |
| PoC funding or credits | Defined evaluation scope and period, baseline, measurable success criteria and owner, cost basis for the test period, and a clear decision after the PoC. Confirm any special approval or submission requirements against current terms. |
| Production-related credits | Customer commitment and ownership, production readiness evidence, relevant architecture risks, and priced ongoing operation. Confirm that any claimed eligible spend and dates are covered by the current terms. |
| Migration Acceleration Program (MAP) | Approved migration scope, phases and milestones, business case or baseline where required, agreement evidence, eligible accounts/resources and dates, and tagging responsibilities and verification evidence. |

## MAP tagging verification

Where MAP tagging applies, check the current AWS guide and the specific agreement for the exact case-sensitive `map-migrated` key, applicable value, resources, accounts, activation, and timing. Ask for the proposed tagging method, how coverage will be checked, exceptions or automated cases, and the owner for remediation. A plan to apply tags, or a claim that resources were tagged, is insufficient to confirm funding eligibility by itself. Treat missing required tagging or agreement evidence as a gap and distinguish proposed controls from verified rollout.

Use the [AWS Partner Funding overview](https://aws.amazon.com/partners/funding/), the [AWS MAP tag key guidance](https://docs.aws.amazon.com/MAP/latest/userguide/tag-key.html), and the [AWS MAP eligibility and resource FAQs](https://docs.aws.amazon.com/MAP/latest/userguide/FAQs.html) as starting sources. Where the authoritative source is restricted, ask for the authorized document or direct the unresolved question to the partner's funding owner.

Workflow inspiration: [Partner SoW Review at upstream commit bae7616](https://github.com/wirjo/sample-apj-sup-sa/tree/bae76163f9f1d7451a025fe5a352ed9049487eed/ai-infra/skills/partner-sow-review). The original repository uses the [MIT No Attribution license](https://github.com/wirjo/sample-apj-sup-sa/blob/bae76163f9f1d7451a025fe5a352ed9049487eed/LICENSE).
