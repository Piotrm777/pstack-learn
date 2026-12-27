---
title: "Explain the Number"
description: "The Explain the Number principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Explain the Number

<span class="doc-tag">Principle · <code>principle-explain-the-number</code></span>

<GuideBox>

**Purpose.** Helps determine whether a measured number actually says what it appears to say. Every result should come with an explanation and information about the measurement conditions.

**When to use it.** Before starting a measurement, and before publishing a result or making a decision based on it.

**What it gives you.** If a page loads twice as fast after a change, the agent checks whether this is due to caching or skipped requests. It attaches the number of runs and the spread of measurements to the result.

</GuideBox>

## Original documentation

**Description:** Apply before you measure, and before you trust, report, or act on a number you measured: a speedup, a regression, a throughput, a latency, or an eval result. Find what limits it, and rule out that it measured something other than the work you think.

- **Write the decision before you run.** Name the result that would change it, and the noise floor. Stop when the run-to-run spread is larger than the effect.
- **Ask "why not double?"** Name the resource or code path that bounds the result, from a profile or counters taken during a run. A guess from reading the code is not a limiter.
- **List what else the number could be measuring** (errors, skipped or cached work, code that never ran, an untuned side, noise, a piece too small to matter) and rule out each one with evidence.
- **Keep the run count, the spread, and the limiter with the number.**

For a performance number, run the [benchmark-checklist](/en/skills/benchmark-checklist) skill. For an eval result, ask whether every run did the task, whether the gap holds across trials and models, and whether the scenario matters.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-explain-the-number/SKILL.md</div>

<<< @/sources/skills/principle-explain-the-number/SKILL.md {md}

</details>

See also: [Perf issue](/en/playbooks/perf-issue), [Hillclimb](/en/playbooks/hillclimb), [Eval](/en/playbooks/eval).
