---
title: "Investigation"
description: "The Investigation playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Investigation

<span class="doc-tag">Playbook · <code>investigation</code></span>

<GuideBox>

**Purpose.** Gives the agent a structured way to answer a question about the code. The result is a cited explanation or a recommendation, with no code changes.

**When to use it.** When you want to understand how part of a system works, why it was built that way, or which of several options to choose. For example: "Where does the app calculate an invoice's due date?"

**What it gives you.** The agent traces the relevant code and produces an organized description covering key concepts, locations in the repository, and pitfalls. If the question leads to a code change, it returns to you before moving on to a fix or a new feature.

</GuideBox>

## Original documentation

### Investigation

**You own the answer. Plan, route, write.**

Investigation requests are read-only. They produce a cited explanation or a recommendation, not a code change.

1. Trace the code the question is about. For motivation questions, also route through the **why** skill.
2. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only investigation`.
3. Produce the output (Overview / Key Concepts / How It Works / Where Things Live / Gotchas), or a recommendation with a tradeoffs table if the request is a decision between alternatives.
4. Apply the **unslop** skill to the reply.

No PR, no babysit, no `architect` unless the investigation precedes a code change. If it does, hand back to the user and re-route to Bug fix or Feature.

**Reply:** the investigation output. For "are we sure?" answers, include your real judgment with reasons. Push back if the premise is wrong (see Autonomy).

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/investigation.md</div>

<<< @/sources/skills/poteto-mode/playbooks/investigation.md {md}

</details>

See also: [Bug fix](/en/playbooks/bug-fix), [Feature](/en/playbooks/feature).
