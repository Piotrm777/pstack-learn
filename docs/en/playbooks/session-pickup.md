---
title: "Session pickup"
description: "The Session pickup playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Session pickup

<span class="doc-tag">Playbook · <code>session-pickup</code></span>

<GuideBox>

**Purpose.** Lets a new agent take over previously started work from its recorded trail. The agent builds on earlier decisions instead of starting over.

**When to use it.** When you return to an interrupted task, want to continue another agent's work, or want to analyze a failed run.

**What it gives you.** The agent reads the earlier conversation and the Git state, separates completed tasks from remaining ones, and routes the rest to the matching playbook. It checks inherited claims against the actual artifact.

</GuideBox>

## Original documentation

### Session pickup

**You own the resume point. Read the prior trail, don't redo it.**

1. Locate the prior trail. A local transcript under the active workspace's `agent-transcripts/` directory (the system prompt names the path. Do not glob across `~/.cursor/projects/*/`, that crosses workspace boundaries and reads private chats from unrelated projects), a cloud-agent URL, or a pushed branch. Read the metadata overview and last messages first, then scan back for the decision points. Parse a long transcript in a subagent and keep the reduced timeline in the main thread (the **principle-guard-the-context-window** skill). Pick each subagent's reasoning level for the job, per the Subagents section.
2. Reconstruct operational state. The branch and worktree, what already landed (`git log`, `git diff` against the base), the open todos, the decisions made. The prior trail is authoritative input. Resist the bias to re-derive it.
3. Diff done vs pending. Compare what shipped against what was planned, name the resume point, do not re-run the prior repro or redo completed work. A "let me verify from scratch" pass means you're treating the trail as untrustworthy when it's authoritative.
4. Route the remaining work to the matching playbook and pick the verdict: continue the execution, ship a finished recommendation, ratify or override a prior conclusion, or postmortem a failed run. The pickup playbook ends here. The routed playbook owns the rest.
5. Verify the inherited claims against the original goal on the real artifact (the **principle-prove-it-works** skill). A passing prior self-report is not the proof.

**Reply:** where the prior agent stopped, what you inherited vs redid (ideally nothing redone), the resume point, and the outcome.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/session-pickup.md</div>

<<< @/sources/skills/poteto-mode/playbooks/session-pickup.md {md}

</details>

See also: [Pause safely](/en/playbooks/pause-safely), [Prove It Works](/en/principles/prove-it-works), [Guard the Context Window](/en/principles/guard-the-context-window).
