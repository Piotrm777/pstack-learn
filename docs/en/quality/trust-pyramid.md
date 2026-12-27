---
title: The inverted pyramid of trust
description: Why coding agents generate slop, the rushing-river and garden metaphors, and the five-layer hierarchy of trust from code and types down to human review.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# The inverted pyramid of trust

<span class="doc-tag">Code Quality · Foundations · <code>pstack 0.15.51</code></span>

<GuideBox>

**Purpose of this page.** Explains the engineering rationale behind `pstack`: why longer prompts alone cannot stop code decay, and in what order to build quality barriers before automating agent loops.

**Core rule.** The quality of agent-generated code depends far more on what the repository itself permits (architecture, types, lint rules, tests) than on how carefully you phrase `AGENTS.md`.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

## Why coding agents produce “slop”

A coding agent amplifies whatever already exists in the repository. When it sees shortcuts, blurry module boundaries, and excuse comments, it treats them as local convention (“how things are done here”) and replicates them across dozens or hundreds of changes per day.

In *“All Code Is Slop (Except Mine)”* at AI Engineer Code Summit 2026, Lauren Tan captures this with two metaphors:
- **Code as a garden:** architectural guardrails and compiler checks form the concrete foundation new code grows around; unremoved workarounds spread across the codebase like weeds.
- **Code as a rushing river:** at high throughput (moving from 3 reviewed PRs a day to hundreds), a rule that lives only in prompt prose loses to sampling variance. Only constraints encoded in repository structure and CI survive.

## Five layers of the inverted pyramid of trust

Rather than catching mistakes manually at the end of a PR, the inverted pyramid pushes enforcement up to the cheapest, fully deterministic gates:

<figure style="margin: 1.5rem 0;">
<svg viewBox="0 0 760 360" width="100%" role="img" aria-label="The inverted pyramid of trust: from code and architecture at the top to human review at the bottom" xmlns="http://www.w3.org/2000/svg" style="max-width: 760px; display: block; margin: 0 auto; font-family: system-ui, -apple-system, sans-serif;">
  <rect x="0" y="0" width="760" height="360" rx="14" fill="#F4F7FA" stroke="#DCE4EE" stroke-width="1.5" />
  <text x="380" y="32" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1D24">The inverted pyramid of trust — the widest gate costs the least</text>
  <polygon points="30,52 730,52 700,104 60,104" fill="#0066CC" />
  <text x="380" y="75" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">1. Code &amp; enforceable architecture (“code as a garden”)</text>
  <text x="380" y="94" text-anchor="middle" font-size="12" fill="#E3F2FD">Directory boundaries, clear module contracts, no “taste-only” patterns</text>
  <polygon points="66,112 694,112 664,164 96,164" fill="#1C7ED6" />
  <text x="380" y="135" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">2. Types, lint rules &amp; AST checks (0 tokens, milliseconds)</text>
  <text x="380" y="154" text-anchor="middle" font-size="12" fill="#E3F2FD">Import restrictions, lint rules over excuse comments, hard CI failures</text>
  <polygon points="102,172 658,172 628,224 132,224" fill="#3FA2EB" />
  <text x="380" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">3. Automated tests &amp; empirical runtime verification</text>
  <text x="380" y="214" text-anchor="middle" font-size="12" fill="#F0F8FF">Integration tests, property-based testing (Bombadil), feature maps</text>
  <polygon points="138,232 622,232 592,284 168,284" fill="#5C7CFA" />
  <text x="380" y="255" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">4. Formal verification (TLA+ / Lean 4) &amp; prompts</text>
  <text x="380" y="274" text-anchor="middle" font-size="12" fill="#EDF2FF">Critical state machines and prompts as guidance, never the sole barrier</text>
  <polygon points="174,292 586,292 556,342 204,342" fill="#D91E63" />
  <text x="380" y="314" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FFFFFF">5. Human code review</text>
  <text x="380" y="332" text-anchor="middle" font-size="11.5" fill="#FCE4EC">Most expensive, final judgment layer — never the first line of defense</text>
</svg>
<figcaption style="text-align: center; font-size: 0.875rem; color: var(--vp-c-text-2); margin-top: 0.5rem;">Quality-gate hierarchy from Lauren Tan’s AI Engineer Code Summit 2026 talk: catching a defect higher in the pyramid lowers both token spend and human review load.</figcaption>
</figure>

### Putting each layer to work in a team

| Layer | What it stops | Execution cost | Practical examples & `pstack 0.15.51` |
|---|---|---|---|
| **1. Code & architecture** | Blurry ownership and “taste-only” patterns | Zero in CI (built into structure) | Explicit directory boundaries, banning fragile APIs in product code (e.g., confining `useEffect` to framework internals), [Four-layer architecture](/en/structure/architecture) |
| **2. Types, lint & AST** | Recurring defect classes and excuse comments | Milliseconds, 0 tokens | `tsc --noEmit`, ESLint rules (`no-restricted-imports`, `no-warning-comments`), [Turn rules into deterministic gates](/en/quality/deterministic-gates) |
| **3. Tests & empirical verification** | Functional regressions and integration bugs | Seconds–minutes in CI | Integration tests, property-based testing (e.g., randomized/adversarial UI inputs), [create-verification-skill](/en/skills/create-verification-skill) |
| **4. Formal verification & prompts** | Subtle state-machine bugs and intent drift | Higher modeling & token cost | [statechart](/en/skills/statechart) (TLA+ / Lean 4), [in-your-own-words](/en/skills/in-your-own-words) → [sharpen](/en/skills/sharpen) |
| **5. Human review** | Business risk, security, and product direction | Team’s scarcest resource | Reviewing runtime evidence rather than hunting typos, [Review evidence, not raw diffs](/en/quality/evidence-review) |

## Three stages of loop maturity (“fix the loop before you automate it”)

In Lauren Tan’s model, autonomous “software factories” are stage three, never stage one:

1. **Low trust (human verifies):** add a lint rule to block new instances of a bad pattern, then clean up legacy occurrences (in her talk, the team grew from 7 to 167 automated rules incrementally over roughly 4 months).
2. **High trust (agent verifies inside the loop):** the agent runs typechecks, linters, tests, and empirical checks itself until the full evidence package turns green ([Verify and ship](/en/guide/06-verify-and-ship)).
3. **Outer loop (automation):** only after the inner loop produces reliable quality does it make sense to trigger it from external events or schedules ([Benny automation](/en/benny/), [Overnight work](/en/guide/07-overnight)).

## Boundaries and the human role

- **Never start at stage 3.** Automating a repository that lacks types, linters, and tests does not speed up delivery — it only accelerates technical debt.
- **Stop stuffing every rule into prompts.** [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure) draws a clear line: the second time you repeat a correction, promote it from layer 4 (prompt) to layer 1 or 2 (architecture or lint).

## Primary sources and context

- **Lauren Tan, AI Engineer Code Summit 2026:** [“All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — the five-layer trust pyramid, the garden metaphor, incremental rule growth (7 → 167), and the three stages of loop maturity.
- **Lauren Tan (`@poteto`) on X:** [“code as a rushing river” thread](https://x.com/poteto/status/2116191971714953262) — why prompt prose loses to automated checks.
- **Community compilation (unofficial `poteto.fyi`):** [Loops You Can Trust](https://poteto.fyi/en/articles/loops-you-can-trust/) — summary of the essay on verification as the bottleneck in agent loops.
