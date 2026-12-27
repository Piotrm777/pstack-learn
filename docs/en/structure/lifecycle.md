---
title: "Task lifecycle in ten steps"
description: "Task lifecycle in ten steps"
---

# Task lifecycle in ten steps

<GuideBox>

**Purpose.** Uses one example to show how a task moves from `/poteto-mode` through a playbook, skills, and principles to a verified PR.

**When to use.** When you know the individual elements of pstack and want to see how they work together during real work.

**In practice.** At each stage, you know what the agent does, which file defines its behavior, and what evidence completes that stage.

</GuideBox>

## Example task

The user sends this prompt:

```text
/poteto-mode users get two notifications after a retry. repro first, then fix and verify.
```

The ten steps below combine the instructions in [`poteto-mode`](/en/entry/poteto-mode) with the [Bug fix](/en/playbooks/bug-fix) playbook. Other playbooks follow a different sequence, but most end with verification and opening a PR.

<FlowDiagram name="lifecycle" />

## Steps

| Step | What the agent does | Source of instructions | Result |
|---|---|---|---|
| 1 | Receives the task. The user selects `/poteto-mode` from the `/` menu before typing the content. | `poteto-mode/SKILL.md` | The skill is attached to the message. |
| 2 | Restates the user's goal and the smallest change that meets it. Reads the principles index. | Non-negotiables and Principles sections | A clear goal that opens subagent briefs, the PR, and the report. |
| 3 | Chooses the Bug fix playbook and copies its steps into the todo list. | `playbooks/bug-fix.md` | A list of steps visible to the user. |
| 4 | Reproduces the bug itself in the appropriate interface. | Bug fix, step 1 | A recorded run that ends in the failure. |
| 5 | Forms hypotheses and eliminates them using runtime evidence. Checks history with `why`. | Bug fix, step 2; [Fix Root Causes](/en/principles/fix-root-causes) | A confirmed root cause. |
| 6 | Plans the fix. If the fix crosses a function boundary, uses `architect`. | Bug fix, step 3 | A defined scope for the fix. |
| 7 | Delegates implementation to a fresh `poteto-agent`. The subagent first reads `worker.md` and `poteto-mode`. | [`poteto-agent`](/en/agents/poteto-agent), [`worker.md`](/en/agents/worker) | A code change whose diff is reviewed by the leading agent. |
| 8 | Checks the same case again in the same interface. | Bug fix, step 4; Prove It Works | Evidence that the bug is gone. |
| 9 | Orders commits: first the failing test, then the fix. Cleans the code before committing and the comments before review. | Bug fix, step 5; `tdd`, `/deslop`, `no-comments` | An ordered history of changes. |
| 10 | Opens a PR and tells the user the cause, the fix, and the verification results. | Opening a PR | A PR ready for review and a report. |

## Where work can stop

- **The bug cannot be reproduced.** The agent tries to reproduce the trigger, narrow the conditions, or add instrumentation. It turns to the user only after exhausting the available options.
- **Evidence disproves a hypothesis.** The agent reverts changes based on that hypothesis.
- **Verification is inconclusive.** This does not count as a pass. The agent reports that result.
- **An action is irreversible.** The agent pauses before a deployment, data deletion, a force-push to a shared branch, or a message to a customer.
- **The user starts another task.** The phrase "new task" causes the agent to choose a playbook again.

## What happens after the PR is opened

Opening a PR does not mean merging it. The Babysit playbook brings the PR to merge readiness by resolving conflicts and handling comments, including [Bugbot comments](/en/entry/bugbot-triage). The Shipping playbook commissions independent verification and only then merges the changes. See [Verify and ship](/en/guide/06-verify-and-ship) for more information.
