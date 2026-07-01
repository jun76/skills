---
name: spec-extraction
description: Extract a layered, implementation-backed specification suite from an existing software project. Use when Codex is asked to create or rebuild a docs/spec directory, convert legacy design notes into spec-driven-development documentation, derive capabilities/contracts/traces from code, or establish a reusable specification format that can reproduce an implementation from specs.
---

# Spec Extraction

## Purpose

Create a `docs/spec/` suite from an existing implementation so future work can start from specifications, not scattered code or stale design notes.
Use current code, tests, runtime schemas, and generated artifacts as evidence; treat old docs as hints only until verified.

## Quick Workflow

1. Inventory the repository: services, entrypoints, API routes, DB models, env files, tests, jobs, queues, UI state, and integration boundaries.
2. Identify user-visible capabilities first. Avoid mirroring folders or class names as capabilities.
3. Write L1/L2 before L3/L4. Keep implementation identifiers out of L1/L2 unless they are domain language.
4. Extract shared contracts for behavior, domain vocabulary, and platform artifacts.
5. Fill trace tables so each contract points back to at least one capability and each capability points to implementation/test evidence.
6. Validate links, stale references, generated summaries, and layer hygiene.

For detailed rules, read `references/spec-suite-guide.md`.
For a final audit checklist, read `references/reconstruction-checklist.md`.

## Standard Output Shape

Create or update this structure unless the project already has a compatible spec suite:

```text
docs/spec/
├── README.md
├── meta/
│   ├── glossary.md
│   ├── maintenance_workflow.md
│   ├── review_checklist.md
│   └── specification_layers.md
├── system/
│   └── context.md
├── services/
├── capabilities/
├── contracts/
│   ├── README.md
│   ├── behavior/
│   ├── domain/
│   ├── platform/
│   └── generated/
└── traces/
    ├── capability_contract_matrix.md
    └── implementation_traceability.md
```

Use `scripts/create_spec_skeleton.py --root <repo> --force` to copy starter templates from `assets/templates/`.
Run it without `--force` when adding a skeleton to a project that may already contain user edits.

## Layer Rules

- `L0`: system boundary and service responsibility. Put in `system/` and `services/`.
- `L1`: capability requirement from the user or upstream-system view.
- `L2`: implementation-independent behavior, state, policy, invariants, error semantics.
- `L3`: contract binding: endpoint, event, DTO field, status vocabulary, protocol, storage contract.
- `L4`: implementation binding: file path, module, table, env var, generated artifact, test path.

Capability specs normally contain `L1` through `L4` in one file. Do not create physical folders named `L1`, `L2`, etc.

## Extraction Rules

- Prefer current implementation over old docs. If a legacy doc conflicts with code, either omit it or mark it obsolete.
- Pull concepts upward: translate variables like `ref_doc_id`, `upload_ids`, `source_id` into domain concepts at L2, then bind the current names at L3/L4.
- Split contracts when multiple capabilities need the same behavior or vocabulary, such as modality, job lifecycle, source identity, retrieval behavior, metadata, env, DB, or API inventory.
- Every contract must have upstream capabilities or service specs. A contract with no upstream owner is probably just an explanation note.
- Generated OpenAPI/DB summaries are L4 evidence. They never replace hand-written L1/L2 behavior.
- Write acceptance criteria as externally observable outcomes, not "the implementation calls X".

## One-Shot Pass Strategy

When the user asks for a first full extraction, produce a coherent draft rather than chasing perfection.
Use this order:

1. `meta/`, `system/context.md`, and service specs.
2. Capability inventory and first capability specs.
3. Cross-cutting contracts.
4. Trace matrices.
5. README and maintenance workflow.
6. Delete or archive obsolete docs after verified facts are moved.

If the project is large, iterate by capability cluster, but keep the trace matrix accurate after each cluster.

## Validation

Before finishing:

- Search for stale legacy paths and obsolete assumptions.
- Check Markdown links in changed spec files.
- Run `git diff --check`.
- Run project tests only if source code changed; docs-only extraction usually does not require product tests.
- Report any known gaps explicitly, especially unsupported APIs, missing tests, or implementation behavior that could not be verified.
