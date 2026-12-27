---
title: "What is pstack"
description: "What is pstack"
---

# What is pstack

<GuideBox>

**Purpose.** Explains what pstack is and the problem it addresses: agents writing a lot of code that nobody has checked.

**When to use.** When you are first learning about pstack and want to know where to start.

**In practice.** You know that daily work starts with `/poteto-mode` and that the agent chooses the other skills itself. You also know the limitations: some features work only in Cursor, and a few tools require a separate plugin.

</GuideBox>

## Less code, more evidence

pstack is a plugin by Lauren Tan, released under the MIT license. It contains skills, which are instruction files the author uses for daily work with coding agents. This site describes version **0.15.51**.

According to the [pstack README](/en/entry/readme), the plugin aims to help you write less code of higher quality. Only when you can trust one agent to write verifiable code does it make sense to run many agents in parallel.

## What pstack contains

| Element | Count | Role |
|---|---|---|
| Entry point | 1 | `/poteto-mode` receives the task and chooses how to work on it. |
| Playbooks | 22 | Define the sequence of steps for specific kinds of tasks, such as fixing a bug or shipping changes. |
| [Tool skills](/en/skills/) | 35 | Perform specific activities: explain code, design a solution, run parallel work, or clean up writing. |
| Principles | 24 | Define how the agent makes decisions, for example by fixing the root cause instead of hiding the symptom. |

The `skills/` directory contains 60 skills: `poteto-mode`, 24 principles, and 35 tool skills. The plugin also includes definitions of two subagents, an official guide in ten chapters, and the dormant [Benny](/en/benny/) automation.

## Your first task

1. Install the plugin with `/add-plugin pstack`.
2. Run `/setup-pstack` and choose a reasoning budget and models.
3. Select `/poteto-mode` from the `/` menu and describe the goal and how to check the result.

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

In this example, the agent chooses the [Bug fix](/en/playbooks/bug-fix) playbook. It first reproduces the bug, then looks for the cause, delegates implementation, and checks the same case again.

## Where pstack runs

pstack was created for Cursor. The adapter described in [pstack in Claude Code](/en/entry/claude-code) lets you use the same skills in Claude Code. Cursor-only features, such as Cursor Automations, are skipped there.

Some commands mentioned by `poteto-mode` are not part of pstack: `/deslop`, `control-ui`, and `control-cli` are in the `cursor-team-kit` plugin.

## Next steps

- [How to read this guide](/en/intro/how-to-read)
- [Four-layer architecture](/en/structure/architecture)
- [Official guide](/en/guide/)
