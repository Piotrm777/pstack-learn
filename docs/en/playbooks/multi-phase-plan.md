---
title: "Multi-phase plan"
description: "The Multi-phase plan playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Multi-phase plan

<span class="doc-tag">Playbook · <code>multi-phase-plan</code></span>

<GuideBox>

**Purpose.** Creates a plan for a large change divided into separate PRs. Each PR has its own dependencies, files, expected result, and verification method.

**When to use it.** When a change requires several phases or several PRs and you want to assess the plan first. For one or two files with an obvious approach, the plan is skipped.

**What it gives you.** You receive a checklist that the executor works through item by item. The plan requires unit tests, checks in the real interface, and performance checks. Implementation starts only after the operator explicitly approves it.

</GuideBox>

## Original documentation

### Multi-phase or multi-PR plan

**You own the plan, not the code. The plan is a checklist an owner runs box by box and the operator audits from the evidence.** The plan is the deliverable. Do not implement.

1. When the change is one or two files with an obvious approach, skip the plan. Say so and stop.
2. Settle open questions by prototype before you write, per `playbooks/prototype.md`. Ask the operator only about a product or preference call that no run can settle.
3. Write the plan file. Open with what changes, the PR ids in landing order, and the dependency graph, which says which PRs are independent and branch from trunk, which wait for which, and the files each may touch. Then one section per PR. One PR is one change with its own evidence (the **sequence-verifiable-units** principle skill). Each section has checkboxes for what it depends on, the files it edits, the one change it builds, the result you see, and its verification.
4. Tests alone are not sufficient verification. A PR is verified only when its unit, live, and perf boxes are all checked. Each live box drives the real surface with a concrete scenario and a pass predicate. The perf box names the metric, the probe, the trunk baseline measured first, and the number that fails. A PR that changes an interaction waits for the operator's review before merge.
5. Hand back the plan path and stop. Execution starts on the operator's explicit go.

**Reply:** the plan path, the PR ids with their dependencies and the review-gated set, and what stays unproven.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/multi-phase-plan.md</div>

<<< @/sources/skills/poteto-mode/playbooks/multi-phase-plan.md {md}

</details>

See also: [Prototype](/en/playbooks/prototype), [Sequence work into verifiable units](/en/principles/sequence-verifiable-units), [Autopilot-stack](/en/playbooks/autopilot-stack).
