---
title: "Authoring a skill"
description: "The Authoring a skill playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Authoring a skill

<span class="doc-tag">Playbook · <code>authoring-a-skill</code></span>

<GuideBox>

**Purpose.** Helps write a new skill or change an existing one so that it contains only instructions that affect the agent's decisions.

**When to use it.** When an agent repeatedly follows the same workflow that no skill describes, or when existing instructions need correcting.

**What it gives you.** The agent checks metadata, the existence of files, and links to other skills. It removes repetition and points to other skills instead of restating their content.

</GuideBox>

## Original documentation

### Authoring or modifying a skill

**You own the skill's voice.**

1. Use the **create-skill** skill (Cursor's built-in for authoring SKILL.md files).
2. Validate the skill: frontmatter has `name` and `description`, referenced files exist, cross-skill links resolve.
3. Test cases if structural. Skip if subjective.
4. Run **Opening a PR**.

When in doubt, delete. Keep only prose that changes a decision. Tell it to do the thing and skip the reason. Explain only when the rule is confusing without one. Match tone to scope. Point at structural sources (types, READMEs, config) per the **encode-lessons-in-structure** principle skill. Delegate to other skills by path. Don't restate. A workflow you keep hitting but isn't captured → propose a new skill.

**Reply:** summary of the skill, key design decisions, validation notes.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/authoring-a-skill.md</div>

<<< @/sources/skills/poteto-mode/playbooks/authoring-a-skill.md {md}

</details>

See also: [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure), [Laziness Protocol](/en/principles/laziness-protocol).
