---
title: "Opening a PR"
description: "The Opening a PR playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Opening a PR

<span class="doc-tag">Playbook · <code>opening-a-pr</code></span>

<GuideBox>

**Purpose.** Prepares completed work for review and opens a pull request. It is the final stage of the other playbooks that deliver changes.

**When to use it.** When changes are ready and verified and you want to present them to the team as a clear set of commits.

**What it gives you.** The reviewer gets a short description of why the change was made, what it covers, its blast radius, and how it was verified. The PR is ready for review immediately.

</GuideBox>

## Original documentation

### Opening a PR

Invoked at the end of every other playbook.

Work from a git worktree off trunk, and keep unrelated work out of it. Rebase into small, landable commits. Run `/deslop` from `cursor-team-kit` over the diff before commit.

Title: `type(scope): subject`, naming a real symbol when one carries the change. Body: a one-minute briefing under 40 lines with these `##` headings in order, dropping empty ones: `## Why`, `## What changed`, `## Scope`, `## Tradeoffs` (only rejected alternatives a reviewer would otherwise ask about), `## Blast Radius`, `## Verification`.

Stack follow-ups by base branch. Open PRs ready, through the run's PR tool with `draft: false`. Without one, use `gh pr create` without `--draft`, or `origin pr create --status open` when Origin's CLI resolves the repository. Opening a PR does not start a babysit.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/opening-a-pr.md</div>

<<< @/sources/skills/poteto-mode/playbooks/opening-a-pr.md {md}

</details>

See also: [Babysit](/en/playbooks/babysit), [Shipping](/en/playbooks/shipping).
