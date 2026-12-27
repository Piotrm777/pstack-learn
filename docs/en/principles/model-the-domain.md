---
title: "Model the Domain"
description: "The Model the Domain principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Model the Domain

<span class="doc-tag">Principle · <code>principle-model-the-domain</code></span>

<GuideBox>

**Purpose.** Organizes knowledge about the domain into one data structure. This gives the code fewer conditions and makes it harder to store a contradictory state.

**When to use it.** When code handles changing state, contains many branches, or assumes the same data structure across different files.

**What it gives you.** An order described by separate flags for "shipped", "cancelled", and "paid" can end up in a contradictory state. A single type defining the allowed order states eliminates such combinations.

</GuideBox>

## Original documentation

**Description:** Apply when writing stateful logic, or when code branches a lot or repeats a shape assumption across files.

Encode the domain in a data structure instead of scattering it across conditionals. The right structure makes invalid states unrepresentable and deletes branches.

Reach for a state machine instead of scattered booleans or phase checks, a typed model instead of loose parameters, a map, registry, or discriminated union instead of branching spread across files, a reducer instead of ad hoc mutations, and an index, queue, or normalized collection where the access pattern calls for it.

Do not force it. Keep boring code when the shape is clear, local, and unlikely to grow, and distrust an abstraction that adds indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an if/else chain by one more branch, or a second boolean that must stay in sync with the first.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-model-the-domain/SKILL.md</div>

<<< @/sources/skills/principle-model-the-domain/SKILL.md {md}

</details>

See also: [Type System Discipline](/en/principles/type-system-discipline), [Foundational Thinking](/en/principles/foundational-thinking).
