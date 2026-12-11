# Synthetic AWS Partner Funding PoC

Use `$sa-proposal-reviewer` to review the following AWS Partner Funding PoC for internal SA readiness. These are fictional values for review. Use the attached-in-text export basis and avoid any account or submission actions.

## SoW v2

- **S1 Use case.** Four-week PoC for an internal document Q&A assistant and a separate policy lookup API. The latter reads static records from DynamoDB and does not invoke a model. The requester is considering PoC funding and has not supplied the actual funding terms.
- **S2 Environment.** One PoC environment in Asia Pacific (Singapore), `ap-southeast-1`. The Q&A assistant uses Amazon Bedrock, S3, and OpenSearch Serverless for the vector index. The policy API uses Amazon API Gateway and DynamoDB.
- **S3 Ownership and acceptance.** The customer owns source data and test identities. The partner configures the PoC. QA checks grounded answers on 40 synthetic questions and exact lookup on 20 known IDs. No production rollout or model training is in scope.
- **S4 AWS estimate.** The SoW lists USD 130 for the month as the complete AWS estimate.

## Supplied calculator export v2

All charges below are monthly USD charges for the one PoC environment.

| Row | Service | Region | Quantity and unit | Estimate |
| --- | --- | --- | --- | --- |
| E1 | Amazon Bedrock inference | us-east-1 | 1 usage bundle at USD 110 | 110 |
| E2 | Amazon S3 data storage | ap-southeast-1 | 1 storage bundle at USD 9 | 9 |
| E3 | Amazon API Gateway | ap-southeast-1 | 1 request bundle at USD 5 | 5 |
| E4 | Amazon DynamoDB | ap-southeast-1 | 1 request bundle at USD 6 | 6 |

No other charges, exclusions, or shared-service arrangements were supplied.
