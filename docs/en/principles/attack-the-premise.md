---
title: "Attack the Premise"
description: "The Attack the Premise principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Attack the Premise

<span class="doc-tag">Principle · <code>principle-attack-the-premise</code></span>

<GuideBox>

**Purpose.** Stops a series of ineffective fixes and draws attention to a shared premise that may be wrong.

**When to use it.** When at least two attempted fixes based on the same assumption have failed the same check.

**What it gives you.** Suppose two fixes that increase the timeout for a server response did not remove the error. Both assumed the server was too slow. The agent tests this premise directly, for example by checking whether the request reaches the server at all.

</GuideBox>

## Original documentation

**Description:** Apply when two or more fixes that share one premise have failed the same gate. Write the premise down and test it directly before you write another fix that assumes it.

When two or more fixes that share one premise have failed the same gate, suspect the premise, not the fixes.

- Write the premise down: the one sentence every failed fix assumed.
- Test it before the next fix. Find an observation that would come out differently if the premise were false, and make it. Look at how the failures are distributed, not only at how large they are.
- If the evidence contradicts the premise, look for what the failures share that it did not predict. If one part always lands on the losing side, change what puts it there instead of adding a mechanism that cleans up after it.

Do not start the next fix before the premise is written down and tested.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-attack-the-premise/SKILL.md</div>

<<< @/sources/skills/principle-attack-the-premise/SKILL.md {md}

</details>

See also: [Fix Root Causes](/en/principles/fix-root-causes), [Bug fix](/en/playbooks/bug-fix).
