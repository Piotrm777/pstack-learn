---
title: "Prove It Works"
description: "The Prove It Works principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Prove It Works

<span class="doc-tag">Principle · <code>principle-prove-it-works</code></span>

<GuideBox>

**Purpose.** Requires direct evidence that a task was completed. An agent's claim, a file timestamp, or successful compilation alone is not enough.

**When to use it.** After completing any task, before the agent declares it done.

**What it gives you.** After adding an export button, the agent clicks it in the running application and checks the downloaded file. If the check fails, it first examines whether the checking method itself was correct.

</GuideBox>

## Original documentation

**Description:** Apply after completing a task, before declaring done. Verify against the real artifact (run the feature, read the actual value, inspect the diff), not a proxy, self-report, or 'it compiles.'

Verify every output by checking the real thing directly: run the feature, read the actual value, inspect the diff. Proxies (file mtimes, self-reports, cached output, "it compiles") do not count. When a check fails, suspect the observation method before the system.

Script the check when you can. A deterministic script that reruns the comparison beats a one-time look. Keep its output where the human can see it, and commit it only when the trail must be auditable later.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-prove-it-works/SKILL.md</div>

<<< @/sources/skills/principle-prove-it-works/SKILL.md {md}

</details>

See also: [Build the Lever](/en/principles/build-the-lever), [Test Behavior, Not Implementation](/en/principles/test-behavior-not-implementation).
