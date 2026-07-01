# Spec Update Map

Use this map to decide which files to update for common implementation changes.

## Common Change Types

| Change | Update specs |
| --- | --- |
| New user-visible workflow | `capabilities/<capability>.md`, traces, service spec if ownership changes |
| Validation/error behavior | Capability L2, L3 status/error binding, acceptance criteria |
| Endpoint/DTO | Capability L3, `contracts/platform/api_inventory.md`, generated OpenAPI summary |
| DB model/table/index | Relevant capability, `contracts/platform/db_schema.md`, generated DB model summary |
| Env var/config default | `capabilities/core_config.md` or service spec, `contracts/platform/env_matrix.md`, env files/scripts |
| Job kind/status/progress/result | Capability, `contracts/platform/job_queue.md`, implementation trace |
| Retrieval/search behavior | `contracts/behavior/retrieval_behavior.md`, query capability, result normalization if shape changes |
| Source/document/artifact identity | Domain contracts for source identity, artifact material, node metadata |
| File type/modality support | `contracts/domain/modality_file_types.md`, ingest/query/preview capability |
| Frontend browser storage/local state | `capabilities/frontend_local_state.md`, implementation trace |
| Service ownership boundary | `services/<service>.md`, system context if boundary changes |
| Test-only path changes | `traces/implementation_traceability.md` |

## Trace Update Rules

Update `capability_contract_matrix.md` when:

- A capability starts using a contract.
- A contract is added, split, merged, or removed.
- A contract's upstream capability list changes.

Update `implementation_traceability.md` when:

- Code paths move.
- Test files are added/removed/renamed.
- Generated artifact commands change.
- Known gaps are resolved or newly discovered.

## Layer Placement

Put facts here:

- L1: "Users can do X."
- L2: "The system validates Y, falls back to Z, and never exposes W."
- L3: "`POST /v1/x` accepts field `y` and returns status `z`."
- L4: "`app/routers/x.py`, table `x_rows`, env var `X_URL`, test `test_x.py`."
