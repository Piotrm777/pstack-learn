---
title: "Redesign From First Principles"
description: "The Redesign From First Principles principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Redesign From First Principles

<span class="doc-tag">Principle · <code>principle-redesign-from-first-principles</code></span>

<GuideBox>

**Purpose.** Helps integrate a new requirement into a system without adding more exceptions. The agent considers a design in which the new requirement existed from the start.

**When to use it.** When a new need does not fit the current solution, for example when an application that supports one currency must start supporting several.

**What it gives you.** The agent reads all affected files, plans a coherent whole, and also updates documentation and examples. It can deliver the change itself in stages.

</GuideBox>

## Original documentation

**Description:** Apply when integrating a new requirement into an existing design.

When integrating a change, don't bolt it onto the existing design. Redesign as if the requirement had been a foundational assumption from the start.

- Read all affected files and understand the current design
- Ask: "if we were writing this from scratch with this new requirement, what would we build?"
- Propagate the change through every reference: types, docs, examples, rationale sections
- Think about the whole redesign, then deliver it incrementally

This is the method for preserving option value when integrating changes into an existing design.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-redesign-from-first-principles/SKILL.md</div>

<<< @/sources/skills/principle-redesign-from-first-principles/SKILL.md {md}

</details>

See also: [Foundational Thinking](/en/principles/foundational-thinking), [Refactoring](/en/playbooks/refactoring).
