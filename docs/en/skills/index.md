---
title: "Tool skills"
description: "Tool skills"
---

# Tool skills

<span class="doc-tag">Tool skills · pstack 0.15.51</span>

<GuideBox>

**Purpose.** A tool skill defines how an agent performs a specific activity: explaining code, designing a change, distributing work, checking a result, or improving writing.

**When to use them.** Describe your goal in `/poteto-mode` and the agent uses the skills it needs. You can also invoke a specific skill directly, such as `/how`. If you do not know which one to choose, ask `/poteto-help`.

**What they give you.** Each activity has a defined process and an expected result. Explanations are based on code or the history of changes, and verification ends with runtime evidence.

</GuideBox>

<SectionHero section="skills" />

## How tool skills work {#how-tool-skills-work}

pstack 0.15.51 has 35 tool skills. Each lives in its own `skills/<name>/` directory and has a main `SKILL.md` file. Some include additional material in a `references/` directory, such as example feature maps or guidance on writing prompts. The pages in this guide include those additional files.

[Playbooks](/en/playbooks/) define the **order of steps**, while tool skills define **how to perform a step**. When a change crosses a function boundary, the agent uses [`architect`](/en/skills/architect). When competing solutions need to be compared, it runs [`arena`](/en/skills/arena), and for parallel work it uses [`swarm`](/en/skills/swarm). Throughout these activities it follows the [principles](/en/principles/).

### Invocation {#invocation}

- **Within a playbook.** [`/poteto-mode`](/en/entry/poteto-mode) runs most skills when its steps need them. It does not, however, run every skill.
- **Directly.** Type a slash command, such as `/interrogate`, when you want more or less than the playbook provides. A good prompt does not need to list an entire sequence of skills.
- **From the user's words.** Only [`/setup-pstack`](/en/skills/setup-pstack) loads from the user's words. The others load when the user types them or when `/poteto-mode` runs them.

### Where to start {#getting-started}

| Situation | Start with |
|---|---|
| You are setting up pstack for the first time | [`setup-pstack`](/en/skills/setup-pstack) |
| You want to understand an unfamiliar subsystem | [`how`](/en/skills/how), then [`why`](/en/skills/why) |
| You are designing a change that spans several modules | [`architect`](/en/skills/architect) |
| You want to check a change before merging | [`interrogate`](/en/skills/interrogate) and [`blast-radius`](/en/skills/blast-radius) |
| The project has no way for an agent to drive the application | [`create-verification-skill`](/en/skills/create-verification-skill) |
| You want to adapt pstack to your own working style | [`automate-me`](/en/skills/automate-me) |

## Tool skill catalog {#catalog}

The seven categories make the list easier to browse. Each page contains an overview followed by the complete original documentation.

### Understanding code and context {#skills-understand}

<CatalogGrid section="skills" category="understand" />

### Framing tasks {#skills-frame}

<CatalogGrid section="skills" category="frame" />

### Design and parallel work {#skills-design}

<CatalogGrid section="skills" category="design" />

### Code review and quality {#skills-review}

<CatalogGrid section="skills" category="review" />

### Verification and decision trails {#skills-verify}

<CatalogGrid section="skills" category="verify" />

### Writing and communication {#skills-writing}

<CatalogGrid section="skills" category="writing" />

### Setting up and customizing pstack {#skills-setup}

<CatalogGrid section="skills" category="setup" />

## Related pages {#related}

- [Agents](/en/agents/poteto-agent): the subagents to which skills delegate work.
- [Four-layer architecture](/en/structure/architecture): where tool skills fit within pstack.
- [Claude Code](/en/entry/claude-code): equivalent tools and commands in another harness.
