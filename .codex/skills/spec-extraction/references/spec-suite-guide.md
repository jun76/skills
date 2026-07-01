# Spec Suite Guide

Use this reference when creating or restructuring a `docs/spec/` suite from an existing implementation.

## Table of Contents

- Repository evidence
- Physical layout
- Layer model
- Capability extraction
- Contract extraction
- Trace tables
- Legacy docs policy
- Generated artifacts

## Repository Evidence

Read current implementation before writing specs.

Useful sources:

- Service entrypoints, routers, controllers, handlers.
- Domain services, repositories, adapters, queue workers.
- DB model definitions and migrations.
- Environment files, compose files, run/stop scripts.
- Frontend API clients, state stores, route definitions, UI flows.
- Tests, fixtures, and generated OpenAPI/DB summaries.
- Legacy docs only as search indexes for possible topics.

Do not preserve a legacy statement unless current code confirms it.

## Physical Layout

Use `docs/spec/` as the authoritative spec root.

| Path | Responsibility |
| --- | --- |
| `meta/` | Layer rules, maintenance workflow, review checklist, glossary. |
| `system/` | L0 system context, actors, services, external systems, core data flows. |
| `services/` | Per-service responsibility, public surface, persistence, config, tests. |
| `capabilities/` | User-visible or upstream-system-visible capabilities, L1-L4. |
| `contracts/behavior/` | Shared behavior such as retrieval, ingest skip, normalization, lifecycle. |
| `contracts/domain/` | Domain vocabulary, identity, metadata, modality, state concepts. |
| `contracts/platform/` | API inventory, DB schema, env matrix, job queue, generated artifact rules. |
| `contracts/generated/` | Machine-generated L4 evidence, not hand-written behavioral specs. |
| `traces/` | Capability-to-contract and spec-to-implementation/test matrices. |

Do not split the tree by layer folders. A capability file contains L1-L4 in order.

## Layer Model

| Layer | Purpose | Allowed identifiers |
| --- | --- | --- |
| L0 | System context and service boundary. | Service names, external systems, high-level flows. |
| L1 | Capability requirement. | Actors, goals, scope, non-goals, domain concepts. No endpoints, classes, tables, env vars. |
| L2 | Behavioral specification. | Preconditions, flows, policies, states, errors, invariants. Use concept labels, not current variable names. |
| L3 | Contract binding. | Endpoints, DTO fields, status/event labels, protocol names, storage contract labels. |
| L4 | Implementation binding. | File paths, modules, tables, env vars, generated artifacts, tests. |

If a word is both domain and implementation language, define the concept at L2 and bind the current field/table/enum at L3/L4.

## Capability Extraction

A capability is a coherent ability a user, UI, API consumer, or upstream system expects.
Examples:

- Source ingest.
- Source preview.
- Semantic query.
- Web chat.
- Job queue lifecycle.
- Runtime config.

Avoid these as capability names:

- File names.
- Class names.
- Service folders.
- Single endpoints unless the endpoint itself is the product capability.

Capability spec shape:

```md
# Capability Spec: Name

Status: draft
Owner: service-or-module
Layers: L1-L4

## L1: Capability Requirement

### Capability Statement

### Scope

### Domain Concepts

## L2: Behavioral Specification

### Preconditions

### Normal Flow

### Alternate / Error Flows

### State Model

### Policy Rules

### Invariants

## L3: Contract Binding

### Interface Binding

### Data Binding

### Status / Event Binding

### Acceptance Criteria

## L4: Implementation Binding

### Code References

### Tests

## Open Questions
```

All subsections are optional except the layer order.

## Contract Extraction

Create contracts when a concept crosses capability boundaries.

Behavior contracts:

- Retrieval behavior, fallback, rerank, fusion.
- Ingest skip and dedup.
- Result normalization.
- Media processing lifecycle.
- Job lifecycle behavior when not purely platform-level.

Domain contracts:

- IDs and identity mapping.
- Modality and file type vocabulary.
- Artifact/material/source relationships.
- Metadata vocabulary.
- Node hierarchy.

Platform contracts:

- API inventory.
- DB schema.
- Environment matrix.
- Job queue tables, statuses, worker behavior.
- Generated artifact rules.

Contract file shape:

```md
# Contract Name

Status: draft

## Scope

## Upstream Capabilities

## Domain Concepts

## Behavioral Specification

## Contract Binding

## Acceptance Criteria

## Implementation Binding

## Tests
```

For platform contracts, replace behavior sections with API/DB/env/job-specific sections when clearer.

## Trace Tables

Maintain two trace views.

Capability contract matrix:

- Contract.
- Primary layer.
- Upstream capability/spec.
- Which L1/L2 requirement the contract concretizes.
- Main L4 evidence.

Implementation traceability:

- Spec document.
- Implementation files.
- Tests.
- Generated artifacts.
- Verification command.
- Known gap.

Trace tables are not summaries. They are navigation surfaces for reviewers and reimplementers.

## Legacy Docs Policy

Legacy docs can be useful as topic indexes.
They are not authoritative until verified.

Recommended handling:

1. Search old docs for topics and names.
2. Verify each claim against code/tests/runtime output.
3. Move verified behavior into `docs/spec/`.
4. Mark unsupported or removed behavior as obsolete in `docs/spec/README.md` or an explicit legacy note.
5. Archive or delete old docs once useful facts are extracted.

## Generated Artifacts

Use generated artifacts for L4 checks:

- OpenAPI route summary.
- DB model summary.
- Env var inventory.
- Package/service inventory.

Keep generated files under `contracts/generated/`.
Do not copy generated details into L1/L2.
