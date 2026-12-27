---
title: "Foundational Thinking"
description: "The Foundational Thinking principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Foundational Thinking

<span class="doc-tag">Principle · <code>principle-foundational-thinking</code></span>

<GuideBox>

**Purpose.** Sets the order of work: data and shared foundations first, then logic. Well-chosen data structures simplify all the code that uses them.

**When to use it.** Before starting implementation, especially when several parts of a program will use the same data or run concurrently.

**What it gives you.** Before adding reservation handling, the agent decides how to store a reservation and who will read it. It checks what happens if two processes change it at the same time, then prepares shared types and tests.

</GuideBox>

## Original documentation

**Description:** Apply before writing logic: choosing core types and data structures, sequencing scaffold-vs-feature work, asking what concurrent actors share. Get the data structures right so downstream code becomes obvious.

Get the data shape right before writing logic. Define core types early, trace every access pattern, and choose structures that match the dominant paths. DRY the structure, not every line.

Before sharing state between actors, ask what happens if another actor modifies it concurrently. If the answer is not "nothing", isolate.

Scaffold first. Whatever helps every later phase (CI, tests, shared types) goes first, after removing dead code. Keep commits small and single-purpose.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-foundational-thinking/SKILL.md</div>

<<< @/sources/skills/principle-foundational-thinking/SKILL.md {md}

</details>

See also: [Model the Domain](/en/principles/model-the-domain), [Separate Before Serializing Shared State](/en/principles/separate-before-serializing-shared-state).
