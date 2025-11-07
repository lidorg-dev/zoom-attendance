<!--
Repository: zoom-attendance
Purpose: Brief, actionable instructions for AI coding agents to get productive in this repository.
Keep this file short (20–50 lines) and focused on discoverable facts and repeatable heuristics.
-->

# Copilot instructions — zoom-attendance

This repository is currently empty (no source files were found at the time this file was generated). Use the steps below to discover project structure and follow the repository's conventions if/when code is added.

1) Quick facts
   - Location: repository root (/workspaces/zoom-attendance).
   - Present files at creation time: `.git/` and `.gitignore` only.
   - Environment: dev container on Ubuntu 24.04 (bash shell).

2) Primary goal for the agent
   - If the user asks for a feature, scaffold minimal, runnable code + README + tests and ask for confirmation before expanding.
   - If the user asks to edit existing code, first run the discovery steps below and only modify files that match the user's request.

3) Discovery checklist (run in this order)
   - Look for high-level manifests: `package.json`, `pyproject.toml`, `requirements.txt`, `go.mod`, `Cargo.toml`, `Gemfile`, `Dockerfile`.
   - Look for source directories: `src/`, `app/`, `service/`, `cmd/`, `server/`, `functions/`.
   - Look for tests: `test/`, `tests/`, files named `*_test.py`, `*.spec.js`, `*_test.go`.
   - Check CI: `.github/workflows/*.yml`, `Makefile`, `taskfile.yml`, `Procfile`.

4) Language/tool detection → recommended next-steps
   - Node (package.json): run `npm ci` then `npm test` (or `pnpm`/`yarn` if lockfile present). Look for `scripts.test`.
   - Python (pyproject.toml/requirements.txt): create a venv, run `pip install -r requirements.txt` or `pip install -e .` and `pytest -q` if tests exist.
   - Go/Rust/etc: run the language's standard test/build commands.

5) Editing rules for agents (constrained and specific)
   - Never add large or opinionated refactors without explicit user approval.
   - When scaffolding, include a single minimal example (app entrypoint, one test, README with how-to-run) and stop.
   - Prefer small, self-contained changes and run quick checks (lint/tests) where possible before committing.

6) Helpful repo-specific examples and search snippets
   - Find tests: `rg "describe\(|it\(|def test_"` or `rg "pytest|unittest|mocha|jest"`.
   - Find CI: `ls -la .github/workflows || rg "workflow" -S .github`.

7) When you can't proceed
   - If the repository is empty but the user asked for a specific feature, propose a minimal scaffold and explicitly list assumptions (language, runtime, frameworks). Get confirmation before proceeding.

8) Who to ask for context
   - Always ask the requesting user for the preferred language/runtime, any existing infra (Zoom APIs?), and sample inputs if not present in the repo.

If you'd like, I can now scaffold a minimal project (Node or Python) for a Zoom-attendance proof-of-concept — tell me which language/runtime you prefer.
