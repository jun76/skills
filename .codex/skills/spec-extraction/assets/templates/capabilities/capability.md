# Capability Spec: Capability Name

Status: draft
Owner: `service-or-module`
Layers: L1-L4

## L1: Capability Requirement

### Capability Statement

TBD.

### Scope

Included:

- TBD.

Excluded:

- TBD.

### Domain Concepts

| Concept | Definition |
| --- | --- |
| TBD | TBD |

## L2: Behavioral Specification

L2 is the most important part of this file.
List as many implementation-independent behavioral requirements as practical in plain prose.
Prefer short declarative bullets that describe observable behavior, policy, state transitions, validation, fallback, cleanup, and invariants.
Do not compress L2 into a summary, and do not jump directly to current variable names, endpoint names, table names, class names, or framework concepts.
If the current implementation uses a concrete label, first describe the concept here, then bind that label in L3 or L4.

### Preconditions

- TBD: Describe every condition that must be true before the capability can start.

### Normal Flow

1. TBD: Enumerate the expected user/system-visible behavior step by step.

### Alternate / Error Flows

- TBD: List validation failures, missing data, unsupported input, partial failure, fallback, retry, cancellation, timeout, and cleanup behavior.

### State Model

| State | Meaning |
| --- | --- |
| TBD | TBD |

### Policy Rules

- TBD: List selection rules, ownership rules, visibility rules, security/path rules, retention rules, compatibility rules, and defaulting behavior.

### Invariants

- TBD: List guarantees that must remain true across implementations.

## L3: Contract Binding

### Interface Binding

| Interface | L2 behavior |
| --- | --- |
| TBD | TBD |

### Data Binding

| Field / payload | Concept |
| --- | --- |
| TBD | TBD |

### Status / Event Binding

| Status / event | Concept |
| --- | --- |
| TBD | TBD |

### Acceptance Criteria

- TBD.

## L4: Implementation Binding

### Code References

- `path/to/code`

### Tests

- `path/to/test`

## Open Questions

- TBD.
