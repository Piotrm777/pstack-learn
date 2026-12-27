---
title: "Minimize Reader Load"
description: "The Minimize Reader Load principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Minimize Reader Load

<span class="doc-tag">Principle · <code>principle-minimize-reader-load</code></span>

<GuideBox>

**Purpose.** Evaluates code from the perspective of someone reading it for the first time. Fewer intermediate layers and less hidden state make a program easier to understand.

**When to use it.** When reviewing code, and when writing or cleaning up code in which data flow is hard to trace.

**What it gives you.** If the number of items in a cart is stored separately and updated in several places, the agent can instead calculate it from the list of items. The reader then does not need to check whether the two values agree.

</GuideBox>

## Original documentation

**Description:** Apply when reviewing or shaping code that's hard to trace. Count layers between question and answer, and hidden state in the reader's head; collapse one-caller wrappers and shrink mutable scope.

Reader load is the work a reader must do to understand code. It has two independent axes: layers to trace between the question and the answer, and hidden or mutable state to hold in their head. Guard both.

- Collapse layers that only forward: wrappers with one caller, adapters with no second implementation, pass-through methods. Inline them.
- Shrink state scope: returns over mutations, locals over fields, fields over module state, module state over globals. Derive instead of sync.
- Name an invariant once at the boundary, not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in under 30 seconds? If not, cut layers or cut state.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-minimize-reader-load/SKILL.md</div>

<<< @/sources/skills/principle-minimize-reader-load/SKILL.md {md}

</details>

See also: [Laziness Protocol](/en/principles/laziness-protocol), [Model the Domain](/en/principles/model-the-domain).
