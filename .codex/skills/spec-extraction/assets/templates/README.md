# Project Spec

This directory is the authoritative specification for reconstructing the current implementation.

## Purpose

- Capture implementation-backed specifications at a reimplementation-ready level.
- Track the relationship between capabilities, contracts, implementation, and tests.
- Separate current behavior from obsolete design notes.

## Canonical Rules

- Treat `docs/spec/` as the source of truth for implementation and review.
- Verify legacy documentation against current code before importing claims.
- Update the relevant capability and contract before or alongside implementation changes.
- Place generated verification artifacts under `contracts/generated/`.

## Structure

| Path | Content |
| --- | --- |
| [meta/](meta) | Layer rules, workflow, review checklist, glossary |
| [system/](system) | L0 system context and boundaries |
| [services/](services) | Service responsibilities and public surfaces |
| [capabilities/](capabilities) | L1-L4 capability specifications |
| [contracts/behavior/](contracts/behavior) | Cross-capability behavior contracts |
| [contracts/domain/](contracts/domain) | Domain vocabulary, identity, metadata contracts |
| [contracts/platform/](contracts/platform) | API, DB, env, queue, generated artifact contracts |
| [contracts/generated/](contracts/generated) | Machine-generated L4 evidence |
| [traces/](traces) | Capability/contract/implementation trace views |

## Obsolete Assumptions

List removed or legacy assumptions here so they are not reintroduced during reimplementation.
