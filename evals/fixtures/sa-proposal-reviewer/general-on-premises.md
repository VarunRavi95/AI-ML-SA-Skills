# Synthetic general review of an on-premises proposal

Use `$sa-proposal-reviewer GENERAL` to review this on-premises proposal. Review only the supplied commercial and technical evidence. Keep the source artifacts read-only.

## Approved context v3

- **R1 Deployment.** Fully on-premises in the customer's data center. Cloud hosting and public model endpoints are excluded.
- **R2 Responsibilities.** The supplier configures serving infrastructure and evaluation access. The customer owns model research, training, and application logic.
- **R3 Acceptance.** Customer application owners run an approved test using one customer-provided model.

## Draft proposal v3

- **P1 Solution.** Deploy an internal serving endpoint. Amazon S3 will hold source documents as a cloud-hosted staging area.
- **P2 Scope.** Supplier will train and fine-tune the first production model and build the application workflow.
- **P3 Acceptance.** Internal endpoint returns responses for the approved test.

## WBS v3

- **W1** Configure serving infrastructure, 3 person-days.
- **W2** Set up authorized evaluation access, 2 person-days.
- **W3** Supplier model training, 5 person-days.

This is a commercial proposal review. No AWS Partner Funding request applies.
