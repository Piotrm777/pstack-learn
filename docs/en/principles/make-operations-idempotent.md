---
title: "Make Operations Idempotent"
description: "The Make Operations Idempotent principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Make Operations Idempotent

<span class="doc-tag">Principle · <code>principle-make-operations-idempotent</code></span>

<GuideBox>

**Purpose.** Makes rerunning an operation safe. An idempotent operation produces the same final state whether it runs once or many times.

**When to use it.** When designing commands, imports, migrations, and loops that may be interrupted by a crash or run again.

**What it gives you.** Before saving, an invoice import checks which invoices already exist and adds only the missing ones. If the import stops halfway, the next run does not create duplicates.

</GuideBox>

## Original documentation

**Description:** Apply when designing commands, lifecycle steps, or processing loops that run amid crashes, restarts, and retries. Converge to the same end state regardless of partial prior runs.

Design every state-changing operation to converge to the correct state however many times it runs and wherever the previous run stopped.

Derive each step from the state that exists, not from what the previous run meant to do. Read the current state, compare it to the goal, and apply only the difference.

Anything a run leaves behind (a lock, a temporary file, a half-written record, a claimed job) must be recognizable as stale by the next run, by evidence that holds wherever the previous run could have stopped. Write to a temporary path and rename it into place.

The test: what happens if this runs twice? What if the previous run crashed at every possible point? If the answer depends on what was left behind, add a reconciliation step.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-make-operations-idempotent/SKILL.md</div>

<<< @/sources/skills/principle-make-operations-idempotent/SKILL.md {md}

</details>

See also: [Build the Lever](/en/principles/build-the-lever), [Separate Before Serializing Shared State](/en/principles/separate-before-serializing-shared-state).
