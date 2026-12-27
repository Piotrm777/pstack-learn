---
title: "Official guide"
description: "Official guide"
---

# Official guide

<GuideBox>

**Purpose.** Walks you through a first real task with pstack, from installation to unattended work.

**When to use.** When you are starting with pstack. Read the chapters in order the first time; afterwards, you can return to individual chapters.

**In practice.** You learn to give the agent a goal and a way to check the result, instead of choosing every skill yourself.

</GuideBox>

## Original documentation

pstack works best when you stop micromanaging the agent. You describe what you want and how you'll know it's done. `/poteto-mode` picks the playbook, runs the other skills as the steps need them, and shows you the evidence. This guide teaches that habit with realistic prompts.

Here's what you'll learn:

1. [Set up pstack](/en/guide/01-setup). Install the plugin and pick your models.
2. [Route work through `/poteto-mode`](/en/guide/02-poteto-mode). Give it a goal and watch it pick a playbook.
3. [Understand the code](/en/guide/03-understand). A read-only investigation, then `/how`, `/why`, `/teach`, and `/recall` before you edit anything.
4. [Design the change](/en/guide/04-design). `/architect`, `/arena`, `/swarm`, `/interrogate`, prototypes, and plans before code locks in a shape.
5. [Build and clean the change](/en/guide/05-build-and-clean). The build playbooks, `/tdd`, `/unslop`, and `/no-comments`.
6. [Verify and ship](/en/guide/06-verify-and-ship). Prove behavior on the real app, formally verify what tests rarely reach, vet numbers with `/benchmark-checklist`, then open a focused PR and drive it to merged.
7. [Run work while you sleep](/en/guide/07-overnight). Trust before loops, an overnight contract, a decision log you can audit, and Projects and automations that scale past one agent.
8. [Steer with principle names](/en/guide/08-principles). The 24 names that redirect an agent mid-task.
9. [Make it yours](/en/guide/09-make-it-yours). Your own mode, `/correct` for repeated mistakes, and how to test a skill change.
10. [Recipes and pitfalls](/en/guide/10-recipes-and-pitfalls). Prompts to copy and mistakes to skip.

Read the pages in order the first time. After that, each page stands alone.

When you're stuck, or can't tell which skill fits, type [`/poteto-help`](/en/skills/poteto-help) with your question:

```text
/poteto-help which skill should i use to review this branch?
```

It answers, hands you a prompt to send, and links the skill or guide page the answer came from. It doesn't start the work, because a pstack run spends real tokens, so you send the prompt when you're ready. It runs only when you type it.

### If you only remember one thing

Give the agent a goal and a way to check it, in your own words:

```text
/poteto-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

You don't need to name a playbook or list skills. "repro first" and a checkable outcome are all the routing signal `/poteto-mode` needs. It matches the Bug fix playbook, copies the steps into a todo list, and calls the right skills as each step fires.

Next: [Set up pstack](/en/guide/01-setup).

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/README.md</div>

<<< @/sources/docs/guide/README.md {md}

</details>
