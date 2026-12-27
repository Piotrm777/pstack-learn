---
title: "How to read this guide"
description: "How to read this guide"
---

# How to read this guide

<GuideBox>

**Purpose.** Describes the layout of the site and suggests reading paths depending on what you are looking for.

**When to use.** Before you start reading, or when you want to quickly find a specific source document.

**In practice.** You know where the overview ends and the documentation begins, how to check the raw source, and where links lead.

</GuideBox>

## Page layout

Every page based on a pstack file has a consistent layout:

1. **Overview** explains the purpose of the document, when to use it, and what it provides in practice.
2. **Original documentation** presents the documentation from pstack. In the Polish version, this section contains a full translation.
3. **Raw source** is a collapsible block containing the verbatim file from pstack 0.15.51. If there is a discrepancy, the original takes precedence.

Commands, skill names, and identifiers remain in English in both languages.

## Choose a path

| You want to | Start with |
|---|---|
| Complete a first task | The [official guide](/en/guide/), read in order starting with setup. |
| Understand how the plugin is built | [File structure](/en/structure/physical), [architecture](/en/structure/architecture), and [task lifecycle](/en/structure/lifecycle). |
| Browse all workflows | [Playbooks](/en/playbooks/), [principles](/en/principles/), and [tool skills](/en/skills/). |
| Check the agent's exact rules | [poteto-mode](/en/entry/poteto-mode) and [worker rules](/en/agents/worker). |
| Use pstack in Claude Code | [pstack in Claude Code](/en/entry/claude-code). |
| Automate handling of Slack reports | [Benny automation](/en/benny/). |

## Navigation and search

The **PL** and **EN** buttons in the top bar switch the same page to the other language. Search runs locally in your browser. You can also switch between light and dark themes.

Links to documents covered by this site lead to the corresponding page in the selected language. Links to helper scripts, directories, and other files without a separate page lead to the pstack repository on GitHub.

## Terminology

The Polish texts retain the terms `playbook`, `skill`, `subagent`, `worktree`, `prompt`, `PR`, `commit`, and `diff`. `Principle` is translated as **zasada**, `root cause` as **przyczyna źródłowa**, `blast radius` as **zasięg skutków**, and `runtime evidence` as **dowody z działania programu**.

## Site coverage

The site contains the complete guide to pstack 0.15.51: 115 pages in Polish and 115 pages in English. It covers the introduction, structure, entry points, agents, official guide, Benny automation, all 22 [playbooks](/en/playbooks/), 24 [principles](/en/principles/), 35 [tool skills](/en/skills/), and [takeaways](/en/takeaways).
