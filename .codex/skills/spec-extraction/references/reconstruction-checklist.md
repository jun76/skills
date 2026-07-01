# Reconstruction Checklist

Use this checklist before declaring a spec extraction complete.

## Layer Hygiene

- L1 describes a user/upstream capability, not a module.
- L1/L2 do not contain file paths, class names, table names, env vars, or endpoint paths.
- L2 defines behavior using domain concepts and observable states.
- L3 binds behavior to interfaces, DTO fields, statuses, events, storage contracts, or protocols.
- L4 lists current implementation and tests.
- Generated artifacts are called out as evidence, not behavioral specs.

## Coverage

- Every public API is represented in a service spec or capability L3 binding.
- Every DB table with product meaning is represented in a platform/domain contract.
- Every env var owner/default/runtime boundary is represented in the env matrix.
- Every background job or ticket lifecycle is represented in a job/lifecycle contract.
- Every shared vocabulary is represented once and referenced elsewhere.
- Every capability has acceptance criteria.
- Every contract has at least one upstream capability/spec.

## Reimplementation Readiness

Ask whether a new implementation team could answer these from specs alone:

- What capabilities must the system provide?
- Which behaviors are required before selecting frameworks?
- Which APIs, statuses, DTO fields, tables, and env vars are externally fixed?
- Which implementation details are current bindings and can change?
- Which tests or generated artifacts prove the binding?
- Which legacy assumptions must not be reintroduced?

## Evidence Checks

- Confirm legacy docs against current code before importing claims.
- Compare service specs to actual entrypoints/routes.
- Compare API inventory to router/OpenAPI output when possible.
- Compare DB schema to models/migrations.
- Compare env matrix to env examples, scripts, compose files, and config models.
- Compare job queue specs to worker/repository code and route tests.
- Compare frontend state specs to browser storage/API client code.

## Final Validation Commands

Use project-appropriate commands. Typical docs-only checks:

```bash
git diff --check
rg -n "docs/design|TODO|TBD|known gap" docs/spec
```

If a Python virtualenv is available, a simple Markdown link check over changed spec files is useful.
Run product tests only when source code changed or the user explicitly asks.
