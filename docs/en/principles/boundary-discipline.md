---
title: "Boundary Discipline"
description: "The Boundary Discipline principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Boundary Discipline

<span class="doc-tag">Principle · <code>principle-boundary-discipline</code></span>

<GuideBox>

**Purpose.** Separates checking incoming external data from the program's actual logic. Data is checked once, when it enters the system.

**When to use it.** When a program reads configuration, command arguments, API responses, or other network data, or when it connects to a framework.

**What it gives you.** An order form checks the amount and currency on submission. The function that calculates tax receives already checked data and does not depend on whether it came from a form or an API.

</GuideBox>

## Original documentation

**Description:** Apply when wiring validation, error handling, or framework adapters. Concentrate guards at system boundaries (CLI, config, network, external APIs); trust internal types and keep business logic in pure functions.

Validate, narrow types, and handle errors where data crosses a system boundary (CLI args, config files, external APIs, network). Inside, trust the types: no re-validation and no redundant nil checks. Parse raw data into domain types at the boundary, and keep transport and framework types out of the public surface. Business logic lives in pure functions with no framework dependencies. The shell that calls them is thin.

Two tests. Is this data crossing a boundary right now? If not, the validation is redundant. Can this be a pure function the shell just calls? If yes, extract it.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-boundary-discipline/SKILL.md</div>

<<< @/sources/skills/principle-boundary-discipline/SKILL.md {md}

</details>

See also: [Type System Discipline](/en/principles/type-system-discipline), [Minimize Reader Load](/en/principles/minimize-reader-load).
