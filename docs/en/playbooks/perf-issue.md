---
title: "Perf issue"
description: "The Perf issue playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Perf issue

<span class="doc-tag">Playbook · <code>perf-issue</code></span>

<GuideBox>

**Purpose.** Ties every optimization to a measurement. The agent does not judge performance solely by reading source code.

**When to use it.** When a specific operation is too slow or uses too many resources and you want a one-off fix. For example: "The order list takes several seconds to open. Speed it up."

**What it gives you.** The agent records a baseline, looks for the cheapest way to remove unnecessary work, and measures again after the fix. The PR reports the numbers before and after the change. To improve one metric over many iterations, use the Hillclimb playbook instead.

</GuideBox>

## Original documentation

### Perf issue

**You own the measurement story. Plan, review, verify the numbers.** Tie every fix to a measurement, don't read source instead of measuring.

1. Capture a baseline trace via the matching control skill. Vet the baseline, and each later number, with the **benchmark-checklist** skill.
2. Trace the code to ground hypotheses. Don't claim a perf ceiling without running it first.
   Try the performance mantras in order, cheapest first:
   1. Don't do it. Stop work whose result nothing uses rather than cheapening it.
   2. Do it, but don't do it again.
   3. Do it less.
   4. Do it later.
   5. Do it when they're not looking.
   6. Do it concurrently.
   7. Do it cheaper.

   When an earlier mantra meets the target, stop.
3. Plan the fix from the trace. If it crosses a function boundary, `architect` first. Delegate implementation to a subagent using your configured perf-issue model (default `claude-opus-5-5-xhigh-fast`). Pick each subagent's reasoning level for the job, per the Subagents section. Review the diff. Capture a post-fix trace.
   Apply the **sequence-verifiable-units** principle skill, verifying each attempt before trying the next.
4. Parse and compare the artifacts (JSON to sqlite, diff). "Inconclusive" or wrong-surface is not a pass. Flag it.
5. Cite the measurement in the PR.
6. Run **Opening a PR**.

For sustained improvement against a metric rather than a one-off fix, use the Hillclimb playbook (`playbooks/hillclimb.md`).

**Reply:** baseline number, post-fix number, delta, artifact path.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/perf-issue.md</div>

<<< @/sources/skills/poteto-mode/playbooks/perf-issue.md {md}

</details>

See also: [Hillclimb](/en/playbooks/hillclimb), [Explain the Number](/en/principles/explain-the-number), [Sequence work into verifiable units](/en/principles/sequence-verifiable-units).
