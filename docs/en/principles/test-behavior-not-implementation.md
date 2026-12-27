---
title: "Test Behavior, Not Implementation"
description: "The Test Behavior, Not Implementation principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Test Behavior, Not Implementation

<span class="doc-tag">Principle · <code>principle-test-behavior-not-implementation</code></span>

<GuideBox>

**Purpose.** Helps write tests that detect real bugs and do not break during ordinary code cleanup.

**When to use it.** Whenever a new test is written or a decision is needed about changing or keeping an existing one.

**What it gives you.** A discount calculation test checks the final amount for a specific cart. It does not check how many times the function called a private helper method.

</GuideBox>

## Original documentation

**Description:** Apply when you write, change, or keep a test. Assert what the code's users can observe, so that the test fails when that behavior breaks and keeps passing when only the internals change.

A test is a claim about what users of the code can observe through its interface: return values, errors, state they can read back, and effects on outside systems. Private helpers, internal call order, and intermediate data are implementation.

Judge each test against two imagined edits:

- **Break the behavior** (a wrong value, a skipped or doubled effect). If the test still passes, it proves nothing. The usual causes are a loose assertion, an expected value computed by the code under test, and an assertion on data the test built itself.
- **Change the internals** and keep every observable result. If the test fails, it is pinned to the implementation.

Keep a test that catches the first edit and survives the second. Rewrite or delete the rest. Drive the code through its public interface with a concrete input, and derive the expected value from the requirement. What an external service receives is behavior. A call to an internal helper is not. Pair "this never happens" with a case where it does happen. Assert the error type that callers branch on, not the message.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-test-behavior-not-implementation/SKILL.md</div>

<<< @/sources/skills/principle-test-behavior-not-implementation/SKILL.md {md}

</details>

See also: [Prove It Works](/en/principles/prove-it-works), [Refactoring](/en/playbooks/refactoring).
