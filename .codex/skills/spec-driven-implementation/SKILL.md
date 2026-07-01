---
name: spec-driven-implementation
description: Follow a docs/spec-based specification-driven implementation workflow in repositories that contain a spec-extraction-style docs/spec directory. Use when Codex is asked to modify code, fix bugs, add features, change APIs, alter persistence/config/jobs/frontend state, or review implementation work while keeping specs, contracts, traces, generated artifacts, and tests aligned.
---

# Spec-Driven Implementation

## Purpose

When a repository has `docs/spec/`, treat it as the implementation contract.
Make code changes through the spec workflow: identify the affected capability/contract, update specs first when behavior changes, implement, verify, and update traceability.

## Quick Workflow

1. Detect `docs/spec/`. If it is absent, proceed normally and mention that no spec suite was found.
2. Read `docs/spec/README.md`, `meta/specification_layers.md`, `meta/maintenance_workflow.md`, and `meta/review_checklist.md` if present.
3. Find the affected capability/service spec and related contracts using `traces/capability_contract_matrix.md` and `traces/implementation_traceability.md`.
4. Decide whether the request changes behavior, contract, or only implementation internals.
5. For behavior or contract changes, update L1/L2/L3 before code. For implementation-only changes, update L4/tests/trace only when evidence changes.
6. Implement the code change without violating the spec.
7. Update platform contracts and generated artifacts for API, DB, env, job queue, or generated-summary changes.
8. Run scoped tests and validation. Record any tests that could not be run.

Use `references/implementation-workflow.md` for detailed decision rules.
Use `references/spec-update-map.md` when deciding which spec files to touch.
Use `scripts/inspect_spec_workflow.py --root <repo>` for a quick spec-suite health and changed-file hint.

## Layer Discipline

- L1/L2 define desired capability behavior. Do not bury behavior changes only in code.
- L2 should be plain language and implementation-independent.
- L3 binds behavior to endpoints, DTOs, status labels, events, storage contracts, and protocols.
- L4 binds the current repository files, modules, tables, env vars, tests, and generated artifacts.
- If code reveals behavior not present in the spec, either add it to the appropriate layer or mark it as a known gap before relying on it.

## Before Editing Code

- Reload every file you will edit.
- Check whether the requested change touches a capability, contract, platform artifact, or trace table.
- If the user asks for a quick implementation and the spec impact is non-trivial, still update the minimal spec slice needed to keep `docs/spec` authoritative.
- Do not preserve old docs or stale comments as authority over current code and `docs/spec`.

## After Editing Code

- Update `traces/implementation_traceability.md` when implementation or tests move.
- Update `traces/capability_contract_matrix.md` when a capability starts/stops relying on a contract.
- Run `git diff --check`.
- Run project tests required by the repository instructions.
- For docs-only changes, product tests may be unnecessary unless repository instructions say otherwise.

## Reporting

In the final response, state:

- Specs/contracts/traces updated.
- Code areas changed.
- Tests or validation run.
- Any spec gaps or follow-up risks.
