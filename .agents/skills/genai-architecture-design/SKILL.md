---
name: genai-architecture-design
description: "Design RAG, agentic AI, Text-to-SQL, multimodal and conversational AI systems with explicit quality and cost trade-offs."
---
# Genai Architecture Design

## Inputs
User journey, data types, permissions, model/region constraints, latency and quality targets.

Use the latest approved opportunity context if accessible. If absent, work from supplied inputs and label gaps. Never assume access to files, accounts, live browsing or cloud credentials. Follow applicable workspace instructions and do not run irreversible or billable operations without explicit authorization.

## Workflow
1. Decide simplest suitable pattern: deterministic workflow, retrieval, single agent or multi-agent only when justified. Compare managed and custom approaches where consequential.
2. Specify ingestion, chunking, metadata/ACL, embeddings, hybrid search/reranking, context budget, citations and fallback for RAG; for SQL specify read-only permissions, schema grounding, query validation and row-level enforcement.
3. Define model routing, tools, state, context limits, streaming, caching, failure modes and escalation. For multimodal/voice add modality preprocessing and timing.
4. Include prompt injection defenses, data access enforcement outside model, sensitive data controls, observability, evaluation, token economics and cost per successful outcome.
5. Verify model/region/tool support before commitments; provide baseline and experiment for quality improvements.

## Deliverables
Architecture options, chosen pattern, data flow, evaluation plan, cost drivers and risks.

## Quality gate
Pattern justified; permissions not delegated to prompts; baseline and failure handling defined.

## Example invocation
Use $genai-architecture-design to design a document RAG assistant with ACL filtering.
