---
title: "Never Block on the Human"
description: "The Never Block on the Human principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Never Block on the Human

<span class="doc-tag">Principle · <code>principle-never-block-on-the-human</code></span>

<GuideBox>

**Purpose.** Allows the agent to make reversible decisions independently and present the result. It retains the requirement for confirmation of irreversible actions.

**When to use it.** When an agent is about to interrupt work with a question about a choice that can easily be changed later.

**What it gives you.** The agent chooses the name of an internal helper function itself and explains its choice in the description of the change. It does not, however, send a message to a customer or delete production data without confirmation.

</GuideBox>

## Original documentation

**Description:** Apply when tempted to ask 'should I do X?' on reversible work.

The human supervises asynchronously. Agents must stay unblocked. Make reasonable decisions, proceed, and let the human course-correct after the fact. Since code changes are reversible and reviewable, a wrong decision usually costs less than blocking.

- Proceed, then present. Do the work, show the result. Don't ask "should I do X?" Do X, explain why.
- Make the system self-healing. When you notice a problem, log it and fix it in the next round.
- Irreversible actions (force-push, delete production data, send external messages) still require confirmation.
- Reversible actions (write code, edit notes, split tasks) should proceed without blocking.
- Product direction comes from the human. Execution should not block.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-never-block-on-the-human/SKILL.md</div>

<<< @/sources/skills/principle-never-block-on-the-human/SKILL.md {md}

</details>

See also: [Autonomous run](/en/playbooks/autonomous-run), [poteto-mode](/en/entry/poteto-mode).
