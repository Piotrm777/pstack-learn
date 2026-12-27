---
title: "how"
description: "The how tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# how

<span class="doc-tag">Tool skill · <code>how</code></span>

<GuideBox>

**Purpose.** Builds a picture of how a subsystem works: its architecture, runtime flow, and division of responsibility across layers and packages.

**When to use it.** Before changing unfamiliar code, when onboarding to a project, or when deciding where a new feature should live.

**What it gives you.** A read-only subagent prepares an explanation for a senior engineer, and the leading agent presents it without substantially rewriting it.

</GuideBox>

## Original documentation

**Description:** Use for \"how does X work\", code walkthroughs before changing something, and placement / ownership / layering questions (\"where should this live\", \"which package owns this\", \"is this the right layer\"). Explains subsystem architecture, runtime flow, onboarding mental models. Use why for motivation.

Explore the codebase to answer "how does X work?" questions.

If the scope is ambiguous, state your interpretation and explore. The user can redirect.

### 1. Explain

Spawn one Task subagent with `subagent_type: generalPurpose` and `readonly: true` that explores and explains in one pass. Give it the user's question and this brief:

> You are writing an architectural explanation for a senior engineer. Explore the codebase and write an explanation that a senior engineer unfamiliar with this area could read and walk away with a solid mental model. They should understand the architecture well enough to start working in it confidently. You have read-only access to the codebase.

### 2. Present

Present the subagent's output. Light edits for clarity or context from the conversation are fine. Do not substantially rewrite it.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/how/SKILL.md</div>

<<< @/sources/skills/how/SKILL.md {md}

</details>

See also: [why](/en/skills/why), [teach](/en/skills/teach).
