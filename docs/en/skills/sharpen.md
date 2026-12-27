---
title: "sharpen"
description: "The sharpen tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# sharpen

<span class="doc-tag">Tool skill · <code>sharpen</code></span>

<GuideBox>

**Purpose.** Makes a task deeper without making it larger, then rewrites the prompt accordingly.

**When to use it.** When you have an initial prompt and want the agent to work like a top specialist in the field. Invoke it with `/sharpen`.

**What it gives you.** A prompt grounded in primary material, specific methods, and an independent way to check the result. Choices that an experiment can settle go to prototyping, while product and preference choices remain yours.

</GuideBox>

## Original documentation

**Description:** Make a task deeper, not bigger, then rewrite the prompt. Use for /sharpen.

I want a deeper version of this task, not a bigger one. Before rewriting it, do four things:

1. Say what a top professional in this field would do here that I'm not asking for.
2. Name the rawest material they would start from instead of what has already been digested for me.
3. Name the specific methods and tools they would use.
4. Say what, other than you or me, would show the result is right.

Then rewrite my prompt to ask for exactly that.

Have the rewritten prompt ask the agent to prototype any choice an experiment can settle and recommend an option based on what it observed. Leave product or preference choices that no experiment can settle for me to make.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/sharpen/SKILL.md</div>

<<< @/sources/skills/sharpen/SKILL.md {md}

</details>
