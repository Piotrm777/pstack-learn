---
title: "Experience First"
description: "The Experience First principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Experience First

<span class="doc-tag">Principle · <code>principle-experience-first</code></span>

<GuideBox>

**Purpose.** Resolves tradeoffs in favor of the person using the product. That user may also be a developer who uses a library or maintains the code.

**When to use it.** When choosing the scope of a feature or how an interface should work, or deciding how many details to polish before shipping.

**What it gives you.** Instead of adding ten filtering options, the agent can polish the three most frequently used ones, including a clear message when a filter returns no results.

</GuideBox>

## Original documentation

**Description:** Apply when product, UX, or feature-scope tradeoffs come up. Choose user delight over implementation convenience; ship fewer polished features over more rough ones.

When implementation convenience conflicts with user delight, choose delight.

- Every feature, control, and option must be justified
- Ship less, ship better (polished experience with three features beats rough one with ten)
- Prototype before committing (design decisions are cheaper in throwaway HTML than production code)
- Get the details right (transitions, alignment, spacing, feedback, error states)
- Tighten the core loop (every feature should serve the central workflow or get out of the way)

The user is whoever consumes the work. For a UI that is the end user. For a library or an internal API it is the colleague who imports it. The engineer who maintains the code next is a user too. Weigh their experience the same way, and explain impact from their perspective.

Foundations should serve the experience. Foundational thinking governs the *sequence* of work. This principle governs the *target*.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-experience-first/SKILL.md</div>

<<< @/sources/skills/principle-experience-first/SKILL.md {md}

</details>

See also: [Prototype](/en/playbooks/prototype), [Foundational Thinking](/en/principles/foundational-thinking).
