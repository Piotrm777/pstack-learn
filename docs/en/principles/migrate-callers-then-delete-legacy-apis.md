---
title: "Migrate Callers Then Delete Legacy APIs"
description: "The Migrate Callers Then Delete Legacy APIs principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Migrate Callers Then Delete Legacy APIs

<span class="doc-tag">Principle · <code>principle-migrate-callers-then-delete-legacy-apis</code></span>

<GuideBox>

**Purpose.** Prevents two versions of the same internal API from being maintained for a long time. Once callers move to the new API, the old one is deleted.

**When to use it.** When changing an internal interface that has no external users requiring backward compatibility.

**What it gives you.** The agent introduces a new function for fetching a customer, updates all calls and tests, and deletes the old function in the same wave of changes.

</GuideBox>

## Original documentation

**Description:** Apply when introducing a new internal API while old callers still exist. Migrate callers and delete the old API in the same wave instead of preserving compatibility layers.

- Update tests to assert the new contract, and delete tests that only protect pre-refactor implementation details

**When this applies:**
- No external users depend on backward compatibility
- The project can absorb coordinated breaking changes
- The new API is part of a simplification or refactor initiative

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md</div>

<<< @/sources/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md {md}

</details>

See also: [Refactoring](/en/playbooks/refactoring), [Outcome-Oriented Execution](/en/principles/outcome-oriented-execution).
