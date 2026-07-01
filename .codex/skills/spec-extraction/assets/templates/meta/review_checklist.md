# Spec Review Checklist

Status: draft

## Common

- The affected capability/service spec is updated.
- The capability-contract matrix is updated.
- Implementation traceability is updated.
- L1/L2 are free of implementation identifiers.
- L3/L4 bindings support the stated L1/L2 behavior.
- Acceptance criteria describe observable outcomes.
- Legacy assumptions are either removed or explicitly marked obsolete.

## API

- Public endpoint changes are reflected in API inventory.
- DTO/status/event changes are reflected in L3 binding.
- Generated OpenAPI summary is refreshed when available.

## DB

- Model/table/constraint/index changes are reflected in DB schema.
- JSON payload ownership and interpretation are documented.

## Environment

- Env vars are reflected across env examples, scripts, compose files, and config docs.
- Bootstrap/runtime/restart-required boundaries are clear.

## Jobs

- Job kind, status, progress, result, cancellation, and worker ownership are documented.

## Frontend State

- Browser/local state ownership is separate from server-owned state.
