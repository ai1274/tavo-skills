---
name: tdd
description: Test-driven development for code features, behavior fixes, and integration tests. Use for test-first, red-green-refactor, or integration test requests, or when a project workflow selects it for a nontrivial, testable behavior change.
---

# Test-Driven Development

Work one observable behavior at a time through red → green. For documentation and purely cosmetic changes, use the appropriate targeted check unless the user requests a behavior test.

Start with the project contract, relevant existing tests and test runner. Use `CONTEXT.md` (if present) and relevant ADRs for domain vocabulary and constraints.

## What a good test is

Tests verify behavior through public interfaces, not implementation details. Code can change entirely; tests shouldn't. A good test reads like a specification: "user can checkout with valid cart" tells you exactly what capability exists, and it survives refactors because it doesn't care about internal structure.

Read [tests.md](tests.md) when you need examples and [mocking.md](mocking.md) when a system boundary needs a test double.

## Seams: where tests go

A **seam** is the public boundary you test at: the interface where you observe behavior without reaching inside. Tests live at seams, never against internals.

Choose the smallest existing public seam that covers the requested behavior. Use the contract, callers and existing tests to settle clear cases and proceed. Ask only when the expected behavior or public boundary is still ambiguous and the choice materially changes the contract, compatibility or scope.

## Anti-patterns

- **Implementation-coupled**: mocks internal collaborators, tests private methods, or verifies through a side channel (querying the database instead of using the interface). The tell: the test breaks when you refactor but behavior hasn't changed.
- **Tautological**: the assertion recomputes the expected value the way the code does (`expect(add(a, b)).toBe(a + b)`, a snapshot derived by hand the same way, a constant asserted equal to itself), so it passes by construction and can never disagree with the code. Expected values must come from an independent source of truth: a known-good literal, a worked example, the spec.
- **Horizontal slicing**: writing all tests first, then all implementation. Bulk tests verify _imagined_ behavior: you test the _shape_ of things rather than user-facing behavior, the tests go insensitive to real changes, and you commit to test structure before understanding the implementation. Work in **vertical slices** instead: one test → one implementation → repeat, each test a **tracer bullet** that responds to what the last cycle taught you.

## Rules of the loop

- **Red.** Write and run one focused test that reproduces the bug or specifies the missing behavior. Confirm the observed failure matches the behavior under test. Check fixture, dependency, or runner errors separately before interpreting the test result.
- **Green.** Make the smallest production change, rerun the same check, then run related checks covering the affected behavior and material boundary cases. Keep optional refactoring separate until green and rerun affected checks after it.
- **Evidence.** Report the red and green results. When the expected failure cannot be demonstrated, state the concrete limitation and use the strongest available targeted reproduction or check. For coverage of existing behavior, a passing baseline is valid. Report it as a coverage check and keep production behavior intact.
