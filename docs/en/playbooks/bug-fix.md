---
title: Bug fix
description: The Bug fix playbook from pstack 0.15.51 — a short guide and the original documentation.
---

# Bug fix

<span class="doc-tag">Playbook · <code>bug-fix</code></span>

<GuideBox>

**Purpose.** This playbook takes an agent from a reported bug to a fix it can demonstrate. Every code change must be supported by evidence collected while the program runs.

**When to use it.** When something behaves incorrectly and you want the agent to find and remove the cause. In `/poteto-mode`, for example: "The selected date disappears after I save the form. Fix it."

**What it gives you.** The agent reproduces the bug itself, narrows down the possible causes, and delegates implementation. It then checks the same case again and reports the result. It does not add safeguards merely because they might help.


**Why and at what cost.** See a realistic bad diff, red/green proof, and operational boundaries in [Stop quick fixes and wrong assumptions](/en/quality/root-cause#path-1-quick-fix).

</GuideBox>

## Original documentation

<!--@include: ../../sources/bug-fix.md{2,}-->

<SourceDoc name="bug-fix" />

Related principle: [Fix Root Causes](/en/principles/fix-root-causes).
