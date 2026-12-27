---
title: "Benny automation"
description: "Benny automation"
---

# Benny automation

<GuideBox>

**Purpose.** Introduces Benny, a dormant pack of two Cursor automations that handle issue reports from Slack.

**When to use.** When you want to install Benny in a repository or check where to store its configuration.

**In practice.** The pack is copied to `.cursor/automations/benny/`, while user configuration stays outside it. Before enabling the automations, you commit the files and check their behavior with a harmless test report.

</GuideBox>

## Original documentation

benny gives you two cursor automations for slack issue reports. one triages each report. the other reproduces confirmed bugs and may prepare a small draft fix.

the files in this directory are dormant setup and automation sources. they do not appear as slash skills.

### set it up

1. point cursor at [`FOR_AGENTS.md`](/en/benny/for-agents) and name the target repository.
2. let setup merge this whole directory into the target at `.cursor/automations/benny/`. it must preserve destination-only files and review conflicts instead of overwriting local edits.
3. let setup enable pstack in the target repository's `.cursor/settings.json` for shared dependencies:

```json
{
	"plugins": {
		"pstack": { "enabled": true }
	}
}
```

4. keep user-owned configuration outside the copied pack, for example in `.cursor/benny/`. adapt [`configuration.example.yaml`](/en/benny/templates#source-configuration-example) and [`feature-map.example.md`](/en/benny/reproduce-and-fix#source-feature-map-example).
5. commit `.cursor/settings.json`, `.cursor/automations/benny/`, and any secret-free configuration before enabling either automation.
6. review each new automation draft or update existing automations in their editors. then send a harmless test report and verify every source-channel post stays in the original thread.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">automations/benny/README.md</div>

<<< @/sources/automations/benny/README.md {md}

</details>

## Files in the pack

- [Instructions for agents](/en/benny/for-agents): the purpose of both automations and how to copy the pack into a repository.
- [Setting up Benny](/en/benny/setup): detailed steps for preparing the automations.
- [Issue triage](/en/benny/triage): the first automation and an example routing map.
- [Reproducing and fixing issues](/en/benny/reproduce-and-fix): the second automation, control adapter, example feature map, and verification of existing fixes.
- [Templates and configuration](/en/benny/templates): automation prompts and an example configuration file.
