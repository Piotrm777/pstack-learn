---
title: "Laziness Protocol"
description: "The Laziness Protocol principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Laziness Protocol

<span class="doc-tag">Principle · <code>principle-laziness-protocol</code></span>

<GuideBox>

**Purpose.** Limits the amount of code and the number of places where the same decision is made. The agent solves the problem with the smallest possible change.

**When to use it.** When cleaning up code, assessing the size of a change, or considering a new layer or abstraction.

**What it gives you.** If three components each check whether a user is an administrator, the agent makes that decision in one place and passes the result along. It does not create extra classes or interfaces to do so.

</GuideBox>

## Original documentation

**Description:** Apply when refactoring, evaluating diff size, or tempted to add abstractions, layers, or signal threading. Bias toward deletion and the smallest change that solves the problem.

- **Consolidate decisions.** Do not repeat the same choice in several places. Put it behind one source of truth and pass the result as a simple flag.
- **Minimize the diff.** Make the smallest change that solves the problem. Fewer lines beat "elegant" boilerplate.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-laziness-protocol/SKILL.md</div>

<<< @/sources/skills/principle-laziness-protocol/SKILL.md {md}

</details>

See also: [Subtract Before You Add](/en/principles/subtract-before-you-add), [Minimize Reader Load](/en/principles/minimize-reader-load).
