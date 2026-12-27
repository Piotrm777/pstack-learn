---
title: "reframe"
description: "The reframe tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# reframe

<span class="doc-tag">Tool skill · <code>reframe</code></span>

<GuideBox>

**Purpose.** Teaches the expert vocabulary for what you are building and shows how neighboring fields solved similar problems.

**When to use it.** When you can describe your idea in your own words but lack the precise vocabulary to instruct an agent. Invoke it with `/reframe`.

**What it gives you.** Between 8 and 12 terms ranked by their effect on what gets built, verified references, and a new description of the project using those terms.

</GuideBox>

## Original documentation

**Description:** Teach the expert words for what the operator is building, borrow words from neighboring fields that solved the same problem, then rewrite their description with them. Use for /reframe.

Teach the operator the expert words for what they are building. Start from their own files, code and description, not a summary.

If their description could name more than one problem, first list the two or three problems it could be, each with the one term that names it and the sign that would tell it apart from the others. Then teach the words for the most likely one and say why you picked it.

1. Give 8 to 12 terms, ranked by how much each would change what gets built. For each, give the word and its meaning in one plain sentence, the part of their description it names, one real project, paper or system that uses it that way, with a link, and what it lets them ask an agent for.
2. Pick 2 or 3 neighboring fields that solved the same shape of problem under other names. For each, say what carries over, where the analogy breaks, and which terms come back.
3. Name what they didn't mention but should care about.
4. Rewrite their description with the new words.

Open every link and confirm it uses the term that way. Cut any citation you can't confirm. No padding.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/reframe/SKILL.md</div>

<<< @/sources/skills/reframe/SKILL.md {md}

</details>
