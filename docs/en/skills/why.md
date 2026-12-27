---
title: "why"
description: "The why tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# why

<span class="doc-tag">Tool skill · <code>why</code></span>

<GuideBox>

**Purpose.** Explains why a system works the way it does, based on the history of decisions: commits, PR discussions, and other records.

**When to use it.** When asking for design rationale, investigating a regression, preparing a postmortem, or checking where a data-backed threshold came from.

**What it gives you.** A cited explanation that separates what the authors wrote from the agent's own inferences and identifies questions the record does not answer.

</GuideBox>

## Original documentation

**Description:** Use for 'why does X work this way', 'why we picked Y', design rationale, regressions, postmortems, or data-backed thresholds. Returns a cited read on decisions and tradeoffs. Use how for runtime behavior.

Answer from the record, not the code: read the commits and PR discussions that introduced the target and each later change, and other sources if the trail is thin. Cite what the authors wrote, mark your own inferences as inferences, and say what the record does not answer.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/why/SKILL.md</div>

<<< @/sources/skills/why/SKILL.md {md}

</details>

See also: [how](/en/skills/how), [teach](/en/skills/teach).
