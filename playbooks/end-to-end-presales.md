# End-to-end presales
1. Meeting processor → solution discovery (stop at cloud/service approval) → opportunity qualification.
2. Technical validation → architecture design; invoke GenAI, agent harness, MLOps or inference sizing as relevant, not automatically.
3. Cost estimation + WBS + acceptance design; reconcile environment counts, workload, service inventory and test thresholds.
4. Solution narrative → SoW generator → proposal reviewer. SA approves before customer submission.
5. Delivery handover → PoC-to-production when evidence is available; accelerator packaging for reusable IP.

Prompt: “Use $sa-meeting-processor on these notes, compare against opportunity-context.json, and propose changes. Stop at decisions requiring approval. After approval, use $aws-technical-validation and $aws-architecture-design, then estimate cost/effort and acceptance. Run $sa-proposal-reviewer GENERAL before I approve the draft.”

For a requested AWS Partner Funding pre-review, use `$sa-proposal-reviewer` with its default mode.
