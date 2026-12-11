---
name: ai-evaluation-engineering
description: "Build reproducible AI evaluation datasets, rubrics, regression tests and safety/performance benchmarks."
---
# Ai Evaluation Engineering

## Inputs
System contract, baseline, representative cases, ground truth, risk and desired metrics.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Define success unit and dataset taxonomy (normal, edge, adversarial, tool/error paths); sample by scenario and avoid leakage. Version cases, prompts/models, tools and fixtures.
2. Select metrics: correctness, retrieval recall/precision, citation faithfulness, task success, tool arguments, policy violations, latency, tokens and cost. Specify denominators and handling of abstentions/errors.
3. Prefer deterministic assertions where possible; calibrate judge rubrics against human labels, blind comparisons and review disagreement. Do not treat model judges as ground truth.
4. Set baseline and proposed thresholds; run repeated tests for stochastic behavior. Record sample size, confidence/uncertainty and per-slice results.
5. Produce reproducible harness plan, regression gating, failure triage and report; execute only in safe environment with approved data and budget.

## Deliverables
Dataset schema, metrics/rubric, baseline, regression suite, evaluation report and release gate.

## Quality gate
Reproducible fixtures; explicit pass/fail; cost/quality captured; no fabricated measured results.

## Example invocation
Use $ai-evaluation-engineering to design a RAG and tool-use regression suite.
