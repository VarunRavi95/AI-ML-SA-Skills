---
name: llm-inference-sizing
description: "Estimate LLM inference GPU memory, KV cache, token throughput, concurrency and economics with explicit benchmark limits."
---
# Llm Inference Sizing

## Inputs
Model config, precision, sequence lengths, arrival rate, target TTFT/TPOT, GPU specs and runtime.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Capture model parameters, layer count, KV heads/head dimension, weights/KV precision, context/output lengths, workload distribution and tensor parallelism. Distinguish dense from MoE total vs active parameters.
2. Use bundled inference_memory.py for theoretical dense weight bytes and unsharded KV bytes (key + value); include runtime/workspace/reserve separately. For quantized formats, sharding, paged cache and MoE verify actual runtime memory behavior; do not equate theoretical fit to deployability.
3. Separate prefill and decode; model request arrival, concurrent sequences and throughput, then validate TTFT/TPOT and p95/p99 via representative load test. Never derive real tokens/s solely from GPU peak FLOPS.
4. Compare batching, quantization, tensor parallelism, cache reuse, runtime and managed/on-prem cost; include HA, power/network/host costs where relevant.
5. Recommend candidate replicas/config, benchmark protocol, bottlenecks, quality checks and headroom. Mark unsupported hardware/model claims unverified.

## Deliverables
Memory worksheet, candidate hardware/config, throughput assumptions, benchmark plan, cost and limitations.

## Quality gate
Units and KV formula correct; no fabricated throughput; model and hardware specs sourced or unknown.

## Example invocation
Use $llm-inference-sizing for an on-prem 32B model with 8k context and concurrent users.
