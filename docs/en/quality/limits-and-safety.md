---
title: Economics, counter-evidence, and safety
description: When heavy agent verification does not pay off, independent counter-evidence (@LabubuNoBB, Zach Lloyd, RELAI), TLA+/Lean 4 boundaries, and a timeless threat model plus safety note for pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Economics, counter-evidence, and safety

<span class="doc-tag">Code Quality · Limits &amp; safety · <code>pstack 0.15.51</code></span>

<GuideBox>

**Purpose of this page.** Balances enthusiasm for skill packs with concrete counter-evidence on token spend, realistic boundaries of formal methods (TLA+ / Lean 4), and a timeless threat model for running coding agents safely.

**Core rule.** Skill packs and multi-model verification carry real cost — on small, well-scoped tasks they can reduce efficiency instead of improving it, and without runtime isolation they can widen the attack surface.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

## Counter-evidence and verification economics: when `pstack` does not pay off

Independent benchmarks from late 2026 make clear that skill packs and multi-agent verification loops are not free. Every metric below should be read alongside its sample size and generalization limits:

| Source (date) | Sample & methodology | Result | Limits & practical takeaway |
|---|---|---|---|
| **`@LabubuNoBB`** (2026-11-05) | 108 controlled Codex runs across 12 frozen tasks (no `pstack`, `pstack` optional, forced `poteto-mode`) | Pass rates: **36/36**, **35/36**, **34/36** (no significant lift), higher token spend and fewer tests | Small closed task set; still confirms that heavy orchestration adds no lift on simple, unambiguous bugs |
| **Zach Lloyd / Warp** (2026-11-06) | Measured adversarial code review inside Warp’s internal “factory” task suite | Roughly **+140% cost** for **+7.5% quality** | Single-team benchmark; shows [interrogate](/en/skills/interrogate) pays off only on high-risk changes, not on every routine PR |
| **RELAI** (`@VoltableCom`, 2026-12-19) | 6 popular skill packs tested on 15 real bugs across Claude Code, Codex, and Antigravity | In **18 of 24 pairings**, agents produced fewer merge-ready fixes than with no skills, usually using more tokens | Small bug count (15); strong warning against blindly loading heavy instruction packs onto every task |
| **Cindy Sridharan** (cited by Lauren Tan, 2026-11-11) | Daily token-budget split on a production team shipping with coding agents | Roughly **70% of tokens** spent on verification, **20–30%** on writing code | Reflects a mature verification loop; confirms that cost shifts from code generation to checking |

### Practical token-budget rule

- **Use the lightweight path (skip full `poteto-mode` and `interrogate`):** for single-file fixes, styling tweaks, and straightforward refactors already covered by strong tests.
- **Use the full workflow and empirical verification:** for cross-module features, unclear root causes, and critical business invariants.
- **Cap parallel subagents and panels:** as `@cu30rry_` notes, the biggest token multiplier in `pstack` comes from multi-agent panels (`arena`, `interrogate`).

## Realistic boundaries of formal methods (TLA+ and Lean 4)

In `pstack 0.15.51`, [statechart](/en/skills/statechart) supports checking TLA+ models with TLC and compiling Lean 4 proofs (added in PR #1366). Lauren Tan herself tempers expectations:

- **What a formal proof gives you:** mathematical certainty that the model satisfies the invariants stated in the spec (e.g., no deadlock in a job queue or no double-transition in a payment state machine).
- **What it does NOT give you:** it does not prove that your spec matches business intent, nor that production TypeScript/SQL code is 100% faithful to the TLA+ model.
- **Use it for:** critical state machines, distributed protocols, retry queues, and financial ledgers. **Skip it for:** ordinary CRUD, UI forms, and thin integrations where types and integration tests give far better return per hour.

## Timeless threat model and safety note for `pstack 0.15.51`

As Andrey Rybka’s AI Engineer talk on real-world attacks against coding agents demonstrates, the primary hazard is combining **untrusted inputs** (issue descriptions, PR comments, npm packages, web pages) with **privileged tools** (shell execution, secrets access, file writes, git push).

### Four durable security controls (version-independent)

1. **Treat repository and web inputs as data, never instructions.** An issue body, code comment, or error log can carry prompt injection attempting to run commands or exfiltrate secrets.
2. **Sandbox before running autonomous loops.** When running [Overnight work](/en/guide/07-overnight) or [Benny automation](/en/benny/), isolate the agent in a container or VM without production credentials, personal tokens, or unrestricted egress.
3. **Apply least privilege to tokens and tools.** An agent working on a feature branch never needs permission to push directly to `main`, publish packages, or read unrelated environment secrets.
4. **Pin skill provenance and versions.** Treat third-party skills as executable code: pin a specific commit or release (`pstack 0.15.51`) and review diffs before upgrading.

### Safety note for `pstack 0.15.51`

`pstack 0.15.51` is a set of Markdown instructions — it is not an OS sandbox or security boundary. Permission enforcement, command approval gates, and secret isolation must always be enforced by the host runtime (sandbox, IDE/CLI approval rules, scoped CI tokens). This guide intentionally omits details of unpatched vulnerabilities and focuses on durable defenses that protect teams across versions.

## Primary sources and context

- **`@LabubuNoBB` on X:** [108 controlled Codex runs with and without `pstack`](https://x.com/LabubuNoBB/status/2118012147334832265).
- **Zach Lloyd (`@zachlloydtweets`) on X:** [measuring adversarial review cost vs. quality (+140% cost, +7.5% quality)](https://x.com/zachlloydtweets/status/2118519684387512450).
- **RELAI (`@VoltableCom`) on X:** [6 popular skill packs vs. no skills across 15 real bugs](https://x.com/VoltableCom/status/2133642402074423596).
- **Lauren Tan (`@poteto`) on X:** [limits of formal methods](https://x.com/poteto/status/2118416074601545968) and [PR #1366 (Lean 4 in `/statechart`)](https://github.com/cursor/plugins/pull/1366).
- **Andrey Rybka, AI Engineer:** [real-world attacks on AI coding agents (YouTube)](https://www.youtube.com/watch?v=5O6jLtoeKrg).
- **`@cu30rry_` on X:** [4 ways to cut token usage in `pstack`](https://x.com/cu30rry_/status/2116156666643145042).
