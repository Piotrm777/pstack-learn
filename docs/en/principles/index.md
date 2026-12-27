---
title: "Principles"
description: "How the 24 engineering principles of pstack 0.15.51 guide agent decisions across all playbooks and skills."
---

# Principles

<span class="doc-tag">Principles · pstack 0.15.51</span>

<GuideBox>

**Purpose.** Principles define how the agent resolves recurring engineering problems: how much code to write, how to design data, what counts as proof, and when to hand work to subagents.

**When to use them.** The agent applies them on its own in `/poteto-mode`. You can also use a principle's name to briefly redirect its work.

**What they give you.** Different playbooks and skills lead to consistent decisions, and the agent's reply shows which principle influenced a specific choice.

</GuideBox>

<SectionHero section="principles" />

## How principles guide the agent {#how-principles-work}

A playbook describes **the order of steps** for a given task. A tool skill describes **how to perform** a specific activity. Principles define **decision criteria** that apply regardless of the chosen workflow.

Each of the 24 principles is a separate skill whose name starts with `principle-`. [`/poteto-mode`](/en/entry/poteto-mode) contains an index that states when each principle applies. At the start of a multi-step task, the agent reads this index, and before applying a principle, it reads that principle's detailed `SKILL.md` file in full.

| Stage of work | Example decision | Principle |
|---|---|---|
| Planning a new feature | The agent settles the data structure before writing logic. | [Model the Domain](/en/principles/model-the-domain) |
| Refactoring | The agent removes dead code before introducing the new structure. | [Subtract Before You Add](/en/principles/subtract-before-you-add) |
| Delegation | The agent hands analysis of large files to a subagent. | [Guard the Context Window](/en/principles/guard-the-context-window) |
| Finishing work | The agent runs the actual feature before declaring the task done. | [Prove It Works](/en/principles/prove-it-works) |

Many playbooks and skills refer to principles directly. For example, [Bug fix](/en/playbooks/bug-fix) refers to sequencing work into verifiable units, and [Refactoring](/en/playbooks/refactoring) names several principles for cleaning up code. Principles also apply when a step does not mention them: the agent applies whichever principle matches the current decision.

## Accountability for decisions {#accountability}

In its reply, the agent names each principle that shaped a decision and the specific choice it changed. It may cite only principles whose detailed `SKILL.md` files it has read in the current session. If the agent names a principle without identifying a decision, it has not applied that principle.

## Steering with principle names {#steering}

You do not need to invoke principles separately. A short comment in the conversation is enough:

```text
use subtract before you add. delete the obsolete adapters first, then design what's left.
```

```text
apply prove it works. run the real import flow and show me the written records.
```

You will find more examples in the official guide chapter: [Steer with principle names](/en/guide/08-principles).

## Principles catalog {#catalog}

The categories follow the grouping in `poteto-mode`.

### Core {#principles-core}

<CatalogGrid section="principles" category="core" />

### Architecture {#principles-architecture}

<CatalogGrid section="principles" category="architecture" />

### Verification {#principles-verification}

<CatalogGrid section="principles" category="verification" />

### Delegation {#principles-delegation}

<CatalogGrid section="principles" category="delegation" />

### Meta {#principles-meta}

<CatalogGrid section="principles" category="meta" />

## Related pages {#related}

- [Playbooks](/en/playbooks/): 22 workflows in which the agent applies these principles.
- [Architecture](/en/structure/architecture): where principles fit into the structure of pstack.
