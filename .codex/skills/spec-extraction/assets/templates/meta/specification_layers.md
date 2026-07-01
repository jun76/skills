# Specification Layers

Status: draft

## Layer Model

| Layer | Name | Role | Allowed content |
| --- | --- | --- | --- |
| L0 | System Context | System boundary and service responsibility. | Services, external systems, high-level data flow. |
| L1 | Capability Requirement | User/upstream-system-visible ability. | Actor, goal, scope, non-goal, domain concept. |
| L2 | Behavioral Specification | Implementation-independent behavior. | Preconditions, flows, state, invariant, policy, error semantics. |
| L3 | Contract Binding | Assign behavior to external contracts. | Endpoint, DTO field, event, status vocabulary, protocol, storage contract. |
| L4 | Implementation Binding | Current repository evidence. | File path, module, table, env var, test path, generated artifact. |

## Physical Layout

The physical layout is by document responsibility, not by layer.
Capability specs contain L1-L4 in one document.

| Path | Main responsibility |
| --- | --- |
| `system/` | L0 system boundary. |
| `services/` | Service responsibility and public surface. |
| `capabilities/` | L1/L2-first capability specs. |
| `contracts/behavior/` | Shared behavior contracts. |
| `contracts/domain/` | Domain vocabulary and identity contracts. |
| `contracts/platform/` | API, DB, env, queue, generated artifact contracts. |
| `traces/` | Cross-document traceability. |

## Identifier Rules

- Keep implementation identifiers out of L1.
- Use domain concepts in L2; bind current names in L3/L4.
- Put endpoint paths, DTO fields, status literals, and protocol names in L3.
- Put file paths, classes, tables, env vars, tests, and generated artifacts in L4.
