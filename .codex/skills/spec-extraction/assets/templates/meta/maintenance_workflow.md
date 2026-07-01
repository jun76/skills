# Spec Maintenance Workflow

Status: draft

## Principles

Specification changes should precede implementation changes where possible.
When extracting from existing implementation, finish by making `docs/spec/` the future entry point.

## Change Procedure

1. Identify the affected capability or service spec.
2. Check `traces/implementation_traceability.md`.
3. Update L1/L2 behavior if the capability changes.
4. Update L3/L4 bindings and contract artifacts.
5. Update trace tables.
6. Run relevant validation and tests.
7. Record known gaps.

## Generated Artifacts

Place generated OpenAPI, DB, env, or inventory summaries in `contracts/generated/`.
Use them as L4 evidence only.

## Legacy Docs

Legacy docs are not authoritative.
Re-use legacy statements only after verifying them against current code/tests/runtime output.
