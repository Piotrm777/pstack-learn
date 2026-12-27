---
title: "Type System Discipline"
description: "The Type System Discipline principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Type System Discipline

<span class="doc-tag">Principle · <code>principle-type-system-discipline</code></span>

<GuideBox>

**Purpose.** Uses the compiler to detect errors before the program runs. Types describe the meaning of data, not just its basic format.

**When to use it.** When designing types, reviewing function arguments, and writing code in a statically typed language.

**What it gives you.** A customer ID and an invoice ID can both be ordinary strings. Giving them separate types prevents the compiler from allowing one to be passed in place of the other.

</GuideBox>

## Original documentation

**Description:** Apply when designing types, reviewing a function signature, or writing code in any statically-typed language. Make illegal states unrepresentable, brand semantic primitives, parse external data at boundaries, exhaust variants, derive from authoritative schemas.

Make the compiler reject impossible states, mismatched primitives, and unhandled variants.

- **Brand semantic primitives.** If two arguments share a primitive type but mean different things, give each its own type. Validate once at creation.
- **External data is untyped until parsed.** JSON, RPC payloads, CLI args, config, environment variables, and database rows go through a parse function at the boundary that returns the typed model.
- **Derive types from authoritative schemas.** When a schema file owns a shape, derive the type from it instead of hand-rolling a parallel one.

For TypeScript syntax, see the **typescript-best-practices** skill.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-type-system-discipline/SKILL.md</div>

<<< @/sources/skills/principle-type-system-discipline/SKILL.md {md}

</details>

See also: [Boundary Discipline](/en/principles/boundary-discipline), [Model the Domain](/en/principles/model-the-domain).
