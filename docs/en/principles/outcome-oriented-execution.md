---
title: "Outcome-Oriented Execution"
description: "The Outcome-Oriented Execution principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Outcome-Oriented Execution

<span class="doc-tag">Principle · <code>principle-outcome-oriented-execution</code></span>

<GuideBox>

**Purpose.** Directs a migration or rewrite straight toward the target architecture. It prevents temporary solutions from becoming permanent over time.

**When to use it.** During planned migrations and rewrites with clearly defined phases.

**What it gives you.** When moving a module to a new API, the team decides in advance on which branch and at which stage some tests may fail. It does not build an extra compatibility layer merely to hide that transitional state.

</GuideBox>

## Original documentation

**Description:** Apply during planned rewrites and migrations with explicit phase boundaries. Converge on the target architecture; don't preserve smooth intermediate states with throwaway compatibility code.

Optimize for the intended, verifiable end state rather than preserving smooth intermediate states.

**Why:** Keeping every intermediate step fully stable often creates temporary compatibility code that becomes long-lived debt. Converge on the target architecture and prove correctness at explicit verification boundaries.

**Core rule:**
- Prioritize end-state integrity over transitional stability
- Intermediate breakage is acceptable when it is planned, scoped, and reversible

**Guardrails:**
- Use this for planned rewrites and migrations with explicit phase boundaries
- Declare where temporary breakage is acceptable
- Keep high-signal checks for actively touched areas while migrating
- Require full static and runtime verification at plan completion

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-outcome-oriented-execution/SKILL.md</div>

<<< @/sources/skills/principle-outcome-oriented-execution/SKILL.md {md}

</details>

See also: [Migrate Callers Then Delete Legacy APIs](/en/principles/migrate-callers-then-delete-legacy-apis), [Multi-phase plan](/en/playbooks/multi-phase-plan).
