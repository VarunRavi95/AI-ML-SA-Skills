---
name: mlops-architecture-design
description: "Design reproducible ML training, deployment, monitoring, model registry and governance workflows."
---
# Mlops Architecture Design

## Inputs
ML problem, datasets, label pipeline, train/inference workload, compliance and deployment targets.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Define data contracts, leakage-safe split, baseline, feature/label processing, dataset version and evaluation metrics.
2. Choose training, experiment tracking, artifact registry, deployment topology and CI/CD based on workload; compare managed vs custom when meaningful.
3. Specify IAM, encryption, network, secrets, model/data lineage, approval and reproducibility; separate environments and access.
4. Define batch/online inference, autoscaling, shadow/canary rollout, rollback, drift and quality monitoring. Retrain on justified triggers with validation, not drift alone.
5. Map costs, operational ownership, data readiness, deployment acceptance and failure recovery.

## Deliverables
MLOps HLD, pipeline stages, deployment plan, monitoring metrics, ownership and risks.

## Quality gate
Data/model lineage explicit; leakage addressed; rollback and quality gate defined.

## Example invocation
Use $mlops-architecture-design for a model training and deployment PoC.
