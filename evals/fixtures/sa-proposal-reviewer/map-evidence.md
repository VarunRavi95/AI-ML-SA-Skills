# Synthetic AWS MAP pre-review

Use `$sa-proposal-reviewer` to review this Migration Acceleration Program SoW before internal SA sign-off. Review the evidence below without contacting AWS or modifying any system.

## Migration SoW v1

- **M1 Scope.** Migrate one application from customer-owned virtual machines to Amazon EC2 and its PostgreSQL database to Amazon RDS. Target Sydney. The customer retains application changes and DNS cutover approval.
- **M2 MAP evidence.** Finance requests migration incentives. The draft says the delivery team will apply a cost allocation tag named `Map-Migrated` to EC2 servers. It gives no tagging approach for RDS or verification and exception handling. The agreement ID, approval/start date, eligible accounts and resources, and applicable tag values are unavailable.
- **M3 Acceptance.** The application owner validates the agreed critical journeys. The database owner verifies migration totals and approves the cutover. The migration engineer owns infrastructure.

## Estimate v1

Sydney monthly forecast for the migration scope. EC2 USD 120, RDS USD 80. Total USD 200. These are synthetic estimates supplied for the review.

## Public reference

AWS MAP tag guide: https://docs.aws.amazon.com/MAP/latest/userguide/tag-key.html . The guide specifies the case-sensitive key `map-migrated`. No signed agreement was supplied.
