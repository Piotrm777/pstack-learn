---
title: "Sequence work into verifiable units"
description: "The Sequence work into verifiable units principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Sequence work into verifiable units

<span class="doc-tag">Principle · <code>principle-sequence-verifiable-units</code></span>

<GuideBox>

**Purpose.** Divides larger work into small steps after which it is clear whether everything works. The order of commits also helps a reviewer understand the change.

**When to use it.** During migrations, series of similar changes, and when planning how to split work into commits and PRs.

**What it gives you.** In a bug fix, the first commit contains a failing test, and the second contains the fix that makes the test pass. If a step fails, it is clear exactly which change caused the problem.

</GuideBox>

## Original documentation

**Description:** Apply to multi-step work (sweeps, migrations, runs of similar edits) and to how you stack commits and PRs. Break work into small units that each end in a verifiable state, check each before the next, and order delivery so the sequence proves itself to a reviewer.

Order work as small units that each end in a state you can check, and do not advance until the current one is green.

In a sweep, migration, or run of similar edits, each unit is a bracket: known-good state, one change, run the check, proceed. Run the per-unit check even when a tool does the edits.

Deliver in the order that proves the work: the failing test first, then the fix. The subtraction before the reshape. The baseline before the treatment. Each commit lands on its own.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-sequence-verifiable-units/SKILL.md</div>

<<< @/sources/skills/principle-sequence-verifiable-units/SKILL.md {md}

</details>

See also: [Bug fix](/en/playbooks/bug-fix), [Multi-phase plan](/en/playbooks/multi-phase-plan).
