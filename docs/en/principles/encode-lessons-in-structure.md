---
title: "Encode Lessons in Structure"
description: "The Encode Lessons in Structure principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Encode Lessons in Structure

<span class="doc-tag">Principle · <code>principle-encode-lessons-in-structure</code></span>

<GuideBox>

**Purpose.** Turns repeated reminders into automatic mechanisms. A rule built into a tool works without relying on the memory of people or agents.

**When to use it.** When the same instruction is written a second time, or the same mistake has to be corrected repeatedly.

**What it gives you.** If developers regularly forget to add a description to a new configuration field, the project can automatically reject such a configuration during a check instead of adding another reminder to the documentation.


**Why and at what cost.** See how to eliminate recurring review feedback without burning LLM tokens in [Turn rules into deterministic gates](/en/quality/deterministic-gates#path-5-recurring-mistakes).

</GuideBox>

## Original documentation

**Description:** Apply when you catch yourself writing the same instruction a second time, or notice a recurring correction. Encode the rule as a lint, metadata flag, runtime check, or script instead of more text.

If the lesson needs judgment and cannot be encoded, make the instruction more prominent and add an example of the failure mode.

**Corollary:** If the fix is structural, only use the structural fix. The instruction is the symptom.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-encode-lessons-in-structure/SKILL.md</div>

<<< @/sources/skills/principle-encode-lessons-in-structure/SKILL.md {md}

</details>

See also: [Build the Lever](/en/principles/build-the-lever), [Authoring a skill](/en/playbooks/authoring-a-skill).
