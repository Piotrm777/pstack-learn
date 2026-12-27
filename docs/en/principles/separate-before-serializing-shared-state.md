---
title: "Separate Before Serializing Shared State"
description: "The Separate Before Serializing Shared State principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Separate Before Serializing Shared State

<span class="doc-tag">Principle · <code>principle-separate-before-serializing-shared-state</code></span>

<GuideBox>

**Purpose.** Removes conflicts between parallel tasks by giving each one a separate place to write. Locks are used only when separation is not possible.

**When to use it.** When several agents, processes, or threads may change the same file, branch, or data at the same time.

**What it gives you.** Three subagents write their audit results to three separate files, and the main agent combines them when creating the report. None of them overwrites the work of the others.

</GuideBox>

## Original documentation

**Description:** Apply when concurrent actors might write to the same file, branch, key, or state object. Eliminate the sharing first; serialize structurally only when one shared writer is a real invariant.

When concurrent actors might write the same file, branch, key, or object, first ask whether they need one shared object or are publishing independent facts. Default to giving each actor its own file, key, branch, or state directory, and merge only where the state is read. Two workers writing their own field into one `state.json` is still shared mutation.

Only when one shared write target is a real invariant, serialize access structurally (a lockfile, a single writer, sequential phases, compare-and-swap). Instructions are not concurrency control, and "we need a lock" is a smell to check first.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-separate-before-serializing-shared-state/SKILL.md</div>

<<< @/sources/skills/principle-separate-before-serializing-shared-state/SKILL.md {md}

</details>

See also: [Visual parity](/en/playbooks/visual-parity), [Foundational Thinking](/en/principles/foundational-thinking).
