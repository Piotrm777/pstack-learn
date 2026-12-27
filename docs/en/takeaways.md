---
title: "Takeaways"
description: "Takeaways"
---

# Takeaways

<GuideBox>

**Purpose.** Connects the elements of pstack into one explanation of why the plugin reduces sloppy code.

**When to use.** After reading the introduction or the official guide, when you want to decide which practices to adopt in your own work.

**In practice.** You get a list of mechanisms that operate at successive stages of work and guidance on where to start in your own project.

</GuideBox>

## Each layer controls a different aspect

The [pstack architecture](/en/structure/architecture) separates the choice of working method, the sequence of steps, the execution of specific activities, and decision criteria. The user provides a goal through [`/poteto-mode`](/en/entry/poteto-mode). The playbook supplies steps the user might forget. Tool skills define how to perform a step, and principles determine which of the possible decisions to choose.

## Before writing code: evidence and design choices

- When fixing a bug, the agent first reproduces it and looks for the [root cause](/en/principles/fix-root-causes). It does not patch the first place that looks suspicious.
- Before writing logic, it defines the data shape. When a change crosses a function boundary, `architect` settles types and module boundaries.
- When it is unclear which option is better, the agent builds prototypes or compares several solutions with `arena`.

## During work: small changes and divided responsibility

The principles favor deleting code and making the smallest change that solves the problem. The leading agent delegates work to [subagents](/en/agents/poteto-agent), but reviews the diff itself and remains responsible for the result. The [worker rules](/en/agents/worker) give subagents the same requirements regardless of who started them.

The agent can make reversible decisions on its own. It pauses before irreversible actions, such as a deployment, data deletion, or a force-push to a shared branch.

## After the change: cleanup and independent verification

The code is cleaned before review, and comments are checked by [Comment Sicko](/en/agents/comment-sicko), which did not write them. Verification takes place in the real application. A successful build is not enough. Before merging, the change is checked by an agent other than the one that wrote it.

## After many tasks: lessons recorded in the repository

If an agent repeats the same mistake, `/correct` changes the architecture, types, lint rules, or tests. Documentation is the last choice, because skipping a written rule does not automatically cause a failure. As a result, subsequent tasks start in an environment that better prevents known mistakes.

## Where to start

1. Run `/setup-pstack` and prepare a verification skill for your project, as described in [Set up pstack](/en/guide/01-setup).
2. Complete one small, real task, stating the goal and the completion condition.
3. Check the evidence presented by the agent.
4. When the same mistake occurs a second time, remove its cause in the repository.
5. Only then leave the agent with [unattended work](/en/guide/07-overnight) or start the [Benny automation](/en/benny/).
