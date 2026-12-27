---
title: "Steer with principle names"
description: "Steer with principle names"
---

# Steer with principle names

<GuideBox>

**Purpose.** Shows how to correct an agent's work mid-task by using the short name of a principle.

**When to use.** When an agent adds unnecessary code, declares success without checking the program, or makes another decision that conflicts with pstack principles.

**In practice.** Instead of writing a long instruction, you name a principle. The agent reads its full description and states in its reply which decision the principle changed.

</GuideBox>

## Original documentation

pstack ships 24 principles as individual skills. `/poteto-mode` reads their index at the start of every multi-step task, applies the ones the task triggers, and names each applied principle in its reply along with the decision it changed.

You don't invoke principles. You use their names to steer. Each name points at a complete rule the agent has already read, so one phrase redirects the work more precisely than a paragraph of instructions.

### Steering in practice

Say the agent is about to bolt a new adapter onto three existing ones:

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

Say it claims success because the build passed:

```text
apply prove it works. run the real import flow and show me the written records.
```

Say two parallel attempts are about to write to the same branch:

```text
separate before serializing shared state. give each attempt its own worktree, no locks.
```

Each phrase lands because the rule behind it is specific. The agent still has to say, in its reply, which decision the rule changed. A principle citation with no decision behind it means the agent named the rule without applying it.

### The 24, briefly

The core principles decide how much to build and when to rethink the design:

- [Laziness Protocol](/en/principles/laziness-protocol) prefers deletion and the smallest change that solves the problem.
- [Foundational Thinking](/en/principles/foundational-thinking) chooses the core data structures before writing logic.
- [Redesign from First Principles](/en/principles/redesign-from-first-principles) integrates a new requirement as if it had been there from day one.
- [Attack the Premise](/en/principles/attack-the-premise) writes down the premise that two or more failed fixes shared and tests it directly before the next fix.
- [Subtract Before You Add](/en/principles/subtract-before-you-add) removes dead weight before building on top of it.
- [Minimize Reader Load](/en/principles/minimize-reader-load) collapses layers and hidden state a reader must hold in their head.
- [Outcome-Oriented Execution](/en/principles/outcome-oriented-execution) converges rewrites on the target design instead of preserving throwaway compatibility states.
- [Experience First](/en/principles/experience-first) chooses the user's result over implementation convenience.
- [Exhaust the Design Space](/en/principles/exhaust-the-design-space) builds two or three competing prototypes when there's no precedent.
- [Build the Lever](/en/principles/build-the-lever) builds the script that does or proves the work, so a reviewer can rerun it. When an agent keeps doing the same thing by hand, have it write the tool or skill it wishes it had. If a script can do a step the same way every time, use the script, and save agents for the judgment calls.

The architecture principles decide where state, validation, and compatibility live:

- [Model the Domain](/en/principles/model-the-domain) encodes repeated rules in one structure, not scattered conditionals.
- [Boundary Discipline](/en/principles/boundary-discipline) validates at the boundary and trusts internal types.
- [Type System Discipline](/en/principles/type-system-discipline) makes illegal states unrepresentable.
- [Make Operations Idempotent](/en/principles/make-operations-idempotent) converges retries on the same end state.
- [Migrate Callers Then Delete Legacy APIs](/en/principles/migrate-callers-then-delete-legacy-apis) migrates and deletes in one wave.
- [Separate Before Serializing Shared State](/en/principles/separate-before-serializing-shared-state) removes the sharing before adding coordination.

The verification principles define what counts as proof:

- [Prove It Works](/en/principles/prove-it-works) verifies the real artifact, not a proxy.
- [Fix Root Causes](/en/principles/fix-root-causes) reproduces and traces to the cause before changing code.
- [Sequence Work into Verifiable Units](/en/principles/sequence-verifiable-units) ends each small unit in a check before starting the next.
- [Test Behavior, Not Implementation](/en/principles/test-behavior-not-implementation) asserts what the code's users can observe, so a test fails when that behavior breaks and survives a change to the internals.
- [Explain the Number](/en/principles/explain-the-number) names what limits a measured number and rules out that it measured something else, before anyone trusts or reports it. [`/benchmark-checklist`](/en/skills/benchmark-checklist) turns it into seven questions you answer from real runs.

The delegation principles keep parallel work sane:

- [Guard the Context Window](/en/principles/guard-the-context-window) routes bulk reading to subagents and keeps findings in the main chat.
- [Never Block on the Human](/en/principles/never-block-on-the-human) proceeds on reversible work and presents the result.

And one meta principle:

- [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure) turns advice you've repeated twice into a lint, check, or script. [`/correct`](/en/skills/correct) applies it to a whole repo, as shown in [Make it yours](/en/guide/09-make-it-yours#fix-the-environment-with-correct).

Don't memorize the list. Skim it now, then come back when you catch the agent doing something a name here would have prevented. That's how the vocabulary sticks.

Next: [Make it yours](/en/guide/09-make-it-yours).

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/08-principles.md</div>

<<< @/sources/docs/guide/08-principles.md {md}

</details>
