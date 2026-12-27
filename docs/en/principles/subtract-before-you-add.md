---
title: "Subtract Before You Add"
description: "The Subtract Before You Add principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Subtract Before You Add

<span class="doc-tag">Principle · <code>principle-subtract-before-you-add</code></span>

<GuideBox>

**Purpose.** Reduces a system's complexity before anything is added to it. It applies to code as well as prompts and documentation.

**When to use it.** Before extending a feature, refactoring, or rewriting part of a system.

**What it gives you.** Before adding a new export format, the agent removes an unused format and duplicate checks. Only then does it build the new feature on the simplified base.

</GuideBox>

## Original documentation

**Description:** Apply when sequencing an addition, refactor, or rewrite. Remove dead code, redundant validators, and stub references first, then build on the simpler base.

When evolving a system, remove complexity first, then build. Default to subtraction.

Make simplification a continual investment. Leave the design slightly simpler and more capable behind the same or smaller surface than you found it.

- Sequence removal before construction
- Cut before you polish (get to the minimum before investing in quality)
- Design for observed usage, not speculative edge cases
- No speculative validators, parsers, or guards beyond what the spec demands
- Simplify prompts (remove redundant instructions, excessive templates)
- When a reference has no novel content, delete it rather than leaving a stub

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-subtract-before-you-add/SKILL.md</div>

<<< @/sources/skills/principle-subtract-before-you-add/SKILL.md {md}

</details>

See also: [Laziness Protocol](/en/principles/laziness-protocol), [Refactoring](/en/playbooks/refactoring).
