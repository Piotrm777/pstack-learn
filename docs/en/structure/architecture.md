---
title: "Four-layer architecture"
description: "Four-layer architecture"
---

# Four-layer architecture

<GuideBox>

**Purpose.** Explains how work is divided between the entry point, playbooks, tool skills, and principles.

**When to use.** When you want to know which file determines the agent's behavior or where to add your own change.

**In practice.** You can trace the path from a single `/poteto-mode` command to specific instructions. You also know what the leading chat is responsible for and what subagents receive.

</GuideBox>

## Four layers

<FlowDiagram name="architecture" />

This division helps you read pstack. The layers are not separate programs: all of them are Markdown files that the agent reads while working.

### 1. Entry

[`/poteto-mode`](/en/entry/poteto-mode) receives the user's task. It states the goal and the smallest change that meets it, reads the principles index, and chooses a playbook. The chat that received the command runs the playbook itself, maintains the todo list, and starts all subagents.

Two other skills help the user: `/setup-pstack` saves the choice of models, and `/poteto-help` answers which skill to use without starting the work.

### 2. Playbooks

A playbook defines **the sequence of steps**. `poteto-mode` copies its steps verbatim into the todo list. If the work is large, cross-cutting, unattended, or does not fit any playbook, the task goes to `figure-it-out`, which designs a separate playbook.

### 3. Tool skills

A tool skill defines **how to perform a specific activity**. For example, `poteto-mode` calls for `architect` when a change crosses a function boundary, `swarm` for parallel work, and `arena` for comparing competing solutions. Most skills run when a playbook step needs them.

### 4. Principles

Principles define **the criteria the agent uses to make decisions**. The index in `poteto-mode` says when each principle applies. Before applying a principle, the agent reads its entire `SKILL.md` file, and in its reply states which decision the principle changed.

## Delegation

| Participant | Responsibility |
|---|---|
| Leading chat | Playbook, todo list, starting subagents, reviewing the diff, and final reply. |
| [`poteto-agent`](/en/agents/poteto-agent) | Delegated coding or helper work. Reads the entire `poteto-mode` skill before starting. |
| [Comment Sicko](/en/agents/comment-sicko) | Comment review. Does not write application code. |
| Other skills, such as `swarm` and `interrogate` | Choose the type of subagents they start themselves. |

Every agent that is started first receives an instruction to read [`worker.md`](/en/agents/worker). This delivers the operator's rules to agents that do not load `poteto-mode` through a user command.

## Customization and other environments

The configuration file written by `/setup-pstack` assigns models to roles. `/automate-me` creates the user's own mode, which still routes work through pstack. In [Claude Code](/en/entry/claude-code), a separate adapter maps Cursor names to the corresponding tools and paths.

## See also

- [File structure](/en/structure/physical)
- [Task lifecycle in ten steps](/en/structure/lifecycle)
