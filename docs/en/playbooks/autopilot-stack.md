---
title: "Autopilot-stack"
description: "The Autopilot-stack playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Autopilot-stack

<span class="doc-tag">Playbook · <code>autopilot-stack</code></span>

<GuideBox>

**Purpose.** Runs full autopilot without merging. It prepares verified PRs, including dependent ones arranged in a stack, and leaves the merge decision to the operator.

**When to use it.** When several tasks build on one another, or when you want agents to prepare a whole series of changes but want to decide on merging yourself.

**What it gives you.** Each dependent PR is based on the branch of the preceding PR. After handing the changes to the operator, nobody pushes further changes without the operator's approval.

</GuideBox>

## Original documentation

### Autopilot-stack

Run the Autopilot-full playbook, but do not merge.

1. **In place of step 5, stop at verified.** Stop when each PR is verified and green at its current head, then hand the PRs to the operator. After the handoff, nobody pushes without the operator's go. Every loop tick prompt names this file, so each tick sees the no-merge rule.
2. **Stack a PR only when it builds on another PR.** This is the one exception to step 3. Base the PR on the other PR's branch in place of trunk, per `playbooks/opening-a-pr.md`. In place of step 2's rebase onto trunk, each PR rebases onto its parent PR's branch, and the stack root rebases onto trunk. A new head on the lower PR restacks the PRs above it, and a PR whose `git patch-id` the restack leaves unchanged keeps its verdict.

**Reply:** list each PR with its verdict, in place of what merged.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/autopilot-stack.md</div>

<<< @/sources/skills/poteto-mode/playbooks/autopilot-stack.md {md}

</details>

See also: [Autopilot-full](/en/playbooks/autopilot-full), [Shipping](/en/playbooks/shipping).
