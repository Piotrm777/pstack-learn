---
title: "interrogate"
description: "The interrogate tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# interrogate

<span class="doc-tag">Tool skill · <code>interrogate</code></span>

<GuideBox>

**Purpose.** Subjects a change or design to an adversarial review by several agents that try to show that something is broken.

**When to use it.** When you want to find blind spots, run a multi-model review, or check a contested design before shipping.

**What it gives you.** A report containing only problems proven by running code. The skill does not apply fixes, leaving the next steps to the user or the leading agent.


**Why and at what cost.** See Zach Lloyd’s benchmark (+140% cost for +7.5% quality) and when adversarial review pays off in [Economics, counter-evidence, and safety](/en/quality/limits-and-safety).

</GuideBox>

## Original documentation

**Description:** Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Adversaries try to break a change or design, and only findings proven by a run survive.

Adversaries try to break a change or a design. A finding survives only when a run proves it. Report the findings. Do not apply fixes.

### Frame

The scope is what the user names. Otherwise it is the branch diff from its merge base with the base branch, through the working tree. State the intent with the **in-your-own-words** skill, from the user's message, the commits, and the PR description. Ask the user when the intent is unclear.

### Fan out

Run Phase A steps 3 and 4 and Phase B of the **arena** skill, with four changes. Read the `interrogate reviewers` line in place of `arena runners`. Copy the scope's uncommitted changes into each worktree. Spawn each adversary as `generalPurpose`. In place of the arena task and rationale, give each adversary the scope, the intent, and this brief:

> Break this change. Prove each finding with a run against the real code, such as a failing test, a repro script, or command output that shows the wrong behavior. For a design or plan, run a prototype or probe the current tree. Keep repros in your own worktree. Report each finding with a title, the exact command, the output it printed, and the output the intent requires. Leave out anything you did not run. That covers style, naming, structure, and risks that need a future change to matter. No findings is a valid result.

### Verify

Verify each finding per arena Phase F by rerunning its command. Keep a finding when the output shows the failure and the failure breaks the intent. Drop the rest. Merge findings that share a root cause.

Skip arena Phases C, D, and E. Adversaries find different failures, so the verdict keeps every verified finding, not one adversary's list.

### Output

- **Intent**: the restatement.
- **Findings**: for each verified finding, the command, its output, how it breaks the intent, and the adversaries that found it. Say "no verified findings" when none survive.
- **Dropped**: for each adversary, the count of dropped findings and why.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/interrogate/SKILL.md</div>

<<< @/sources/skills/interrogate/SKILL.md {md}

</details>
