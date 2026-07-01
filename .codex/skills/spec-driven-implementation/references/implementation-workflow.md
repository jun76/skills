# Implementation Workflow

Use this reference after the skill triggers and `docs/spec/` exists.

## Table of Contents

- Classify the change
- Read the right specs
- Update order
- Implementation rules
- Validation rules
- Final response

## Classify the Change

Behavior change:

- New user-visible capability or workflow.
- Changed validation, fallback, cleanup, permission, state transition, or error semantics.
- Changed result shape, sorting, filtering, lifecycle, persistence meaning, or UI state ownership.

Contract change:

- Endpoint, method, request/response field, event, status label, protocol, DB table/column/index, env var, queue kind/status/result, generated OpenAPI/DB summary.

Implementation-only change:

- Refactor, performance improvement, bug fix that restores existing specified behavior, test-only improvement, internal helper extraction.

If unsure, assume behavior/contract impact and update a small spec slice.

## Read the Right Specs

Always start with:

- `docs/spec/README.md`
- `docs/spec/meta/specification_layers.md`
- `docs/spec/meta/maintenance_workflow.md`
- `docs/spec/meta/review_checklist.md`

Then use traces:

- `docs/spec/traces/capability_contract_matrix.md` to find contracts for a capability.
- `docs/spec/traces/implementation_traceability.md` to find code/tests for a spec.

Then read affected:

- `capabilities/*.md` for L1/L2 behavior.
- `contracts/behavior/*.md` for cross-capability behavior.
- `contracts/domain/*.md` for vocabulary/identity/metadata.
- `contracts/platform/*.md` for API/DB/env/jobs/generated artifacts.
- `services/*.md` for service ownership.

## Update Order

Behavior or contract change:

1. Update capability L1/L2 in plain language.
2. Update or add contract L2/L3 when behavior crosses capabilities.
3. Update L3 bindings, acceptance criteria, and platform contracts.
4. Implement code.
5. Update L4 references, tests, generated artifacts, and traces.
6. Run validation.

Implementation-only change:

1. Confirm existing spec already describes the intended behavior.
2. Implement code.
3. Update L4 references or trace tables only if paths/tests/evidence changed.
4. Run validation.

Bug fix:

1. Identify whether the bug is a violation of existing spec or missing spec.
2. If missing spec, add behavior and acceptance criteria first.
3. Add or update tests that fail without the fix where practical.
4. Fix code.
5. Run tests.

## Implementation Rules

- Specs are not a dumping ground for code details. Keep code identifiers in L3/L4.
- Do not change code to match stale legacy docs. Update specs from current desired behavior.
- Keep acceptance criteria observable from outside the implementation.
- When adding env vars, update all repo-mandated env files/scripts and `env_matrix`.
- When changing DB models, update DB contract and generated DB summary if the project supports it.
- When changing API routes/DTOs, update API inventory and OpenAPI generated summary if available.
- When changing job queues, update job queue contract and affected capability.
- When changing frontend local state, update frontend/local-state capability.

## Validation Rules

Minimum:

```bash
git diff --check
```

Recommended for spec suites:

```bash
rg -n "TODO|TBD|known gap|docs/design" docs/spec
```

Run repository tests according to local instructions.
If source code changed and a standard test script exists, prefer the standard script.
If only Markdown changed, product tests are usually not required unless explicitly requested.

## Final Response

Keep it concise.
Mention:

- Changed specs/contracts/traces.
- Changed code.
- Tests/validation.
- Any known gaps or skipped checks.
