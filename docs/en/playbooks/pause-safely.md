---
title: "Pause safely"
description: "The Pause safely playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Pause safely

<span class="doc-tag">Playbook · <code>pause-safely</code></span>

<GuideBox>

**Purpose.** Stops the agent's work at a safe point and saves everything another agent needs to resume it without prior context.

**When to use it.** Only when you explicitly ask to pause the work. It does not apply when you tell the agent to keep going.

**What it gives you.** The agent finishes or backs out of the current step, saves uncommitted changes in a single commit, and writes a note with the next steps. Pausing itself does not open a new PR or push changes.

</GuideBox>

## Original documentation

### Pause safely

**You own a clean stop. Leave a checkpoint a cold-start agent can resume from.** This is explicit only. On "keep going", "going to bed, keep going", or "don't stop", do not pause.

1. Stop at a safe boundary. Finish the current atomic step or back out of it. Start nothing new, and cancel any nested subagents.
2. Take no irreversible action to pause. No PR and no push unless you already had one out.
3. Make the work durable. Commit uncommitted edits as one clear `wip:` commit on the current branch so nothing is lost. If the tree is broken, say so in the commit body in one line.
4. Write the resume note off-context. Capture intent, what you were doing, progress and what's verified, current state, next steps, key files, and gotchas. For the compaction trigger write it to a file like `/tmp/<slug>-resume.md`. If a show-me-your-work trail exists, point at it instead of duplicating it.

**Reply:** where you are in the loop, what's on disk versus still in your head (paths, no diff dumps), the commits you made and whether the tree is clean, and the first action on resume. This is a pause, not a final report.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/pause-safely.md</div>

<<< @/sources/skills/poteto-mode/playbooks/pause-safely.md {md}

</details>

See also: [Session pickup](/en/playbooks/session-pickup), [Autonomous run](/en/playbooks/autonomous-run).
