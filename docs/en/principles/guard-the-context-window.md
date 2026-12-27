---
title: "Guard the Context Window"
description: "The Guard the Context Window principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Guard the Context Window

<span class="doc-tag">Principle · <code>principle-guard-the-context-window</code></span>

<GuideBox>

**Purpose.** Protects the limited capacity of an agent's context window, the amount of information an agent can take into account in one conversation.

**When to use it.** When an agent processes long files, large logs, or transcripts, repeatedly reads the same data, or plans parallel work.

**What it gives you.** The main agent gives a subagent a large memory dump to analyze. It receives brief findings and does not load the entire dump into its own conversation.

</GuideBox>

## Original documentation

**Description:** Apply when context is filling up: large outputs, long files, repeated reads, fan-out planning. Route bulk to subagents; keep summaries in the main thread, not raw payloads.

**Why:** Context overflow degrades reasoning quality, creates compression artifacts, and halts progress.

**Pattern:**
- **Size phases and cap scope.** Limit files per phase, set turn budgets, account for mechanism costs.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-guard-the-context-window/SKILL.md</div>

<<< @/sources/skills/principle-guard-the-context-window/SKILL.md {md}

</details>

See also: [Trace forensics](/en/playbooks/trace-forensics), [Runtime forensics](/en/playbooks/runtime-forensics).
