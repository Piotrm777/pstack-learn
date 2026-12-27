---
title: "architect"
description: "The architect tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# architect

<span class="doc-tag">Tool skill · <code>architect</code></span>

<GuideBox>

**Purpose.** Settles the structure of a solution before any code is written. The agent compares two different designs and stays involved during implementation.

**When to use it.** Before non-trivial work where writing code too early could lock in the wrong structure. Invoke it with `/architect` or ask the agent to design something.

**What it gives you.** A design in which each piece of state has one owner, each task has one way of being done, and callers need to know as little as possible about the modules they use.

</GuideBox>

## Original documentation

**Description:** Sketch types, signatures, and module structure before code, then stay in the loop while implementation fills in. Use for /architect, 'architect this', 'design this', or non-trivial work where jumping to code would lock in the wrong shape.

Before writing code, trace every system the change touches, then sketch two different shapes for it (types, signatures, module boundaries) and pick the one where each piece of state has one owner, each task has one way to do it, and callers need to know least. Redesign instead of patching if workarounds repeat.

For a large or contested design, run the **arena** skill instead of sketching alone.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/architect/SKILL.md</div>

<<< @/sources/skills/architect/SKILL.md {md}

</details>

See also: [arena](/en/skills/arena), [Redesign from first principles](/en/principles/redesign-from-first-principles).
