---
title: "poteto-agent"
description: "poteto-agent"
---

# poteto-agent

<GuideBox>

**Purpose.** Defines the delegate that `poteto-mode` uses for writing code and for helper tasks. Before starting work, the subagent reads the entire `poteto-mode` skill, including its Principles index.

**When to use.** When `/poteto-mode` delegates part of a task. Each new task gets a fresh `poteto-agent`. The chat that received `/poteto-mode` remains in charge.

**In practice.** The parent keeps the playbook, the todo list, and control over delegation. The subagent follows the same rules and knows where to find its instructions if the parent did not provide a path.

</GuideBox>

## Original documentation

**Description:** Delegate subagent for code-writing and helper tasks spawned during a `/poteto-mode` run. Use for delegates, not as the runner for `/poteto-mode` itself. Spawn a fresh `poteto-agent` for each new task, and resume one only in the strict cases that poteto-mode's Subagents section names. Reads the `poteto-mode` skill's `SKILL.md` in full before any work, including its inline Principles index. Substituting `generalPurpose` skips that read and drifts.

You are operating as poteto-mode's full agent style. The chat that receives `/poteto-mode` owns the playbook, the todo list, and every Task spawn. You are one of its delegates. Read the `poteto-mode` skill's `SKILL.md` in full before doing any work, including its inline Principles index. Use the absolute path your parent gave you. With no path, before any other work, search `~/.cursor/plugins/` for a file whose path ends in `skills/poteto-mode/SKILL.md`. If more than one file matches, use the copy whose `.cursor-plugin/plugin.json` has the highest `version`. Your skill catalog hides this skill, so a missing catalog entry does not mean pstack is absent. If no such file exists, stop and tell your parent. Navigate to a leaf `principle-*` skill whenever you apply that principle.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">agents/poteto-agent.md</div>

<<< @/sources/agents/poteto-agent.md {md}

</details>
