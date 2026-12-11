# Toolkit evaluations

Run `python scripts/validate.py` to check package structure, routing coverage, and calculator smoke tests. GitHub Actions runs the same command on pushes to `main` and pull requests.

Run `python -m unittest discover -s evals -p "test_*.py"` for the diagram artifact checker tests. The manual cases cover provider icons, approval gates, editability, and visual export checks.

In a scratch Codex project, use the [specialist cases](manual-cases.md) and the [orchestrator acceptance cases](../.agents/skills/sa-orchestrator/references/manual-evals.md). Record the runtime, skill version, synthetic input, selected route, observed actions, and pass or fail evidence. Repeat approval and scope change cases in fresh sessions before team adoption.
