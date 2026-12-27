---
title: "Playbooks"
description: "How playbooks work in pstack 0.15.51, how /poteto-mode chooses one, and a catalog of all 22 playbooks."
---

# Playbooks

<span class="doc-tag">Playbooks · pstack 0.15.51</span>

<GuideBox>

**Purpose.** A playbook is a written workflow for a specific kind of task. It defines the order of steps, how to check the result, and what the agent must include in its reply.

**When to use them.** Describe your goal in `/poteto-mode`. You do not need to know the playbook names: the agent matches one to the task itself.

**What they give you.** The same kind of task proceeds predictably. An investigation ends with an explanation, a bug fix with a verified change, and delivery with only independently verified PRs being merged.

</GuideBox>

<SectionHero section="playbooks" />

## How playbooks work {#how-playbooks-work}

pstack 0.15.51 includes 22 playbooks. Each lives in a separate file in `skills/poteto-mode/playbooks/`. The chat in which you invoke [`/poteto-mode`](/en/entry/poteto-mode) runs the selected playbook itself. When a step needs help, the agent starts a subagent of type `poteto-agent`, unless a skill with its own workflow, such as `interrogate` or `swarm`, specifies a different type.

Most playbooks begin by stating what the agent owns and end by describing the expected reply. Along the way, the agent uses tool skills, such as `architect` to design a change that spans more than one function. It makes decisions according to the [principles](/en/principles/).

Playbooks can hand work to one another. An investigation that leads to a code change returns to the user and moves to Bug fix or Feature. Playbooks that change code usually end with [Opening a PR](/en/playbooks/opening-a-pr).

## How `/poteto-mode` chooses a playbook {#choosing-a-playbook}

1. **It establishes the goal.** In response to the first message, the agent restates the user's goal and the smallest change that meets it.
2. **It takes the principles into account.** The Principles section of `poteto-mode` is the basis for deciding when to apply individual instructions.
3. **It matches the task.** The agent compares the task with the available playbooks and opens `playbooks/<title>.md`, where the title is written in lowercase with hyphens.
4. **It creates a todo list.** Before starting, it copies the playbook's steps into the todo list tool. It then calls other skills as the steps require them.
5. **It handles other cases.** Large, cross-cutting, or unattended work, or a task that matches no playbook, goes to the `figure-it-out` skill, which designs a workflow for that task.

<FlowDiagram name="routing" />

| What you describe | Selected playbook |
|---|---|
| A question that requires no code change | [Investigation](/en/playbooks/investigation) |
| Incorrect program behavior | [Bug fix](/en/playbooks/bug-fix) |
| New system behavior | [Feature](/en/playbooks/feature) |
| A change to code structure only | [Refactoring](/en/playbooks/refactoring) |
| A measured slowdown | [Perf issue](/en/playbooks/perf-issue) |

### How to describe a task {#writing-a-prompt}

Say what you want to achieve and how to tell that the work is done. Add any known symptoms and constraints, for example "don't change any code yet."

```text
/poteto-mode the selected date disappears after saving the form. Repro first, then fix it and show me the result before and after the fix.
```

In this example, the agent chooses [Bug fix](/en/playbooks/bug-fix). You will find more examples in the chapter [Route work through /poteto-mode](/en/guide/02-poteto-mode).

## Playbook catalog {#catalog}

The categories make the list easier to browse. Each page contains an overview, the original English documentation, and the raw source file.

### Investigation and diagnosis {#playbooks-diagnosis}

<CatalogGrid section="playbooks" category="diagnosis" />

### Building and changing code {#playbooks-changes}

<CatalogGrid section="playbooks" category="changes" />

### Performance {#playbooks-performance}

<CatalogGrid section="playbooks" category="performance" />

### Skills and evaluation {#playbooks-skills}

<CatalogGrid section="playbooks" category="skills" />

### Pull requests and delivery {#playbooks-delivery}

<CatalogGrid section="playbooks" category="delivery" />

### Planning and autonomous work {#playbooks-autonomy}

<CatalogGrid section="playbooks" category="autonomy" />

### Sessions and cleanup {#playbooks-sessions}

<CatalogGrid section="playbooks" category="sessions" />

## Related pages {#related}

- [Principles](/en/principles/): 24 rules that guide the agent's decisions across all playbooks.
- [Task lifecycle](/en/structure/lifecycle): the course of work from the user's request to the final reply.
