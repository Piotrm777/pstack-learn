---
title: What problem are you facing?
description: Diagnostic map for the Code Quality section — from a daily coding-agent symptom to a deterministic CI gate, risk model, and curated sources for pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# What problem are you facing?

<span class="doc-tag">Code Quality · Diagnostic map · 7 pages · <code>pstack 0.15.51</code></span>

<GuideBox>

**Purpose of this section.** Instead of walking through plugin files one by one, this section starts from a concrete daily engineering symptom and leads to an executable quality gate (a test, type contract, lint rule, or CI artifact), clear cost limits, and the right `pstack` workflow.

**Inclusion rule.** Every path ends with a deterministic check that fails red on broken code and passes green on fixed code — or states the explicit cost and safety boundary where a human must decide.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

## Symptom map: from repository pain to a CI gate

Pick the symptom that matches your current pull request or coding-agent session:

| Daily engineering symptom | Quality path | Entry point in `pstack` (0.15.51) | Deterministic check |
|---|---|---|---|
| **1. The agent patches the symptom (“quick fix”) and the bug comes back** elsewhere | [Stop quick fixes and wrong assumptions](/en/quality/root-cause#path-1-quick-fix) | [Bug fix playbook](/en/playbooks/bug-fix), [Fix Root Causes](/en/principles/fix-root-causes), [Understanding code](/en/guide/03-understand) | Regression test reproducing the root cause: red before the fix, green after |
| **2. The agent wrote working code, but not what you meant** | [Stop quick fixes and wrong assumptions](/en/quality/root-cause#path-2-intent) | [in-your-own-words](/en/skills/in-your-own-words) → [reframe](/en/skills/reframe) → [sharpen](/en/skills/sharpen) → [poteto-mode](/en/entry/poteto-mode) | Type contract or integration test encoding acceptance criteria before implementation |
| **3. The code works, but it is bloated slop with excuse comments** | [Turn rules into deterministic gates](/en/quality/deterministic-gates#path-3-slop-and-comments) | [no-comments](/en/skills/no-comments) (Comment Sicko subagent), [Minimize Reader Load](/en/principles/minimize-reader-load) | ESLint / AST rule in CI rejecting banned patterns and workaround comments |
| **4. The PR is too large for an honest review (“LGTM”)** | [Review evidence, not raw diffs](/en/quality/evidence-review#path-4-evidence-review) | [Verify and ship](/en/guide/06-verify-and-ship), [create-verification-skill](/en/skills/create-verification-skill), `empirical(ly)` | CI evidence package: typecheck, property-based test, and required PR evidence sections |
| **5. The same mistake keeps returning in review and burns tokens** | [Turn rules into deterministic gates](/en/quality/deterministic-gates#path-5-recurring-mistakes) | [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure), [correct](/en/skills/correct), selective [interrogate](/en/skills/interrogate) | New type, lint rule, or test running locally before the next LLM loop |

## All pages in the “Code Quality” section

- **[The inverted pyramid of trust](/en/quality/trust-pyramid)** — why AI produces slop, the rushing-river and garden metaphors, and the five-layer quality barrier hierarchy.
- **[Stop quick fixes and wrong assumptions](/en/quality/root-cause)** — Paths 1 & 2: fixing root causes and aligning intent before the first line of code.
- **[Turn rules into deterministic gates](/en/quality/deterministic-gates)** — Paths 3 & 5: turning recurring review feedback and excuse comments into lint rules and types.
- **[Review evidence, not raw diffs](/en/quality/evidence-review)** — Path 4: evaluating large pull requests through runtime artifacts and property-based tests.
- **[Economics, counter-evidence, and safety](/en/quality/limits-and-safety)** — when agent verification does not pay off (`@LabubuNoBB`, Zach Lloyd, RELAI), TLA+/Lean 4 limits, and the threat model for `pstack 0.15.51`.
- **[Primary sources and context](/en/quality/sources)** — curated bibliography of 32 verified links separated into primary sources, industry context, and unofficial compilations.
