---
title: Review evidence, not raw diffs
description: Code quality path 4 — how to evaluate large agent pull requests using runtime evidence packages, property-based tests, and empirical verification in pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Review evidence, not raw diffs

<span class="doc-tag">Code Quality · Path 4 · <code>pstack 0.15.51</code></span>

<GuideBox>

**Problem this page solves.** Large agent-generated pull requests (500–2,000 lines changed) exhaust human reviewer attention and end in rubber-stamp “LGTM” approvals that ship regressions to production.

**What you get.** A concrete PR evidence package template, practical usage of [create-verification-skill](/en/skills/create-verification-skill) and the `empirical(ly)` cue in `pstack 0.15.51`, a copyable property-based test plus CI evidence check, and clear boundaries for when line-by-line review is still mandatory.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

---

## Path 4: The PR is too large for an honest review (“LGTM”) {#path-4-evidence-review}

### 1. Symptom and bad PR description

An agent opens a pull request touching 28 files with a summary made purely of unverified claims:

```markdown
## Summary (BAD PR DESCRIPTION — claims without evidence)
- Refactored billing module and retry handling.
- Added form validation and error states.
- Everything looks clean and should work as expected.
```

The reviewer skims a dozen screens of diff, lacks time to replay six edge cases manually, and clicks “Approve.” After deployment, network failures render a blank screen because the agent only exercised the happy path with mocks.

### 2. Core thesis in two sentences

Once code generation becomes an order of magnitude cheaper, verification — not writing lines of code — becomes the true bottleneck (*Verification Is the Bottleneck*, *Loops You Can Trust*). Instead of asking humans to visually inspect every generated line, require the agent to attach a verifiable **evidence package** backed by live execution, property-based tests, and CI gates.

### 3. Steps in `pstack` (0.15.51) and without the plugin

**In `pstack 0.15.51`:**
1. Generate a project-specific verification skill with [create-verification-skill](/en/skills/create-verification-skill) (and keep it current with [maintain-verification-skill](/en/skills/maintain-verification-skill)) so the agent drives the real application surface rather than brittle mocks.
2. Follow [Verify and ship](/en/guide/06-verify-and-ship) and [Prove It Works](/en/principles/prove-it-works).
3. Cue hard runtime checks with **`empirical(ly)`** (e.g., “prove empirically against the running server”), pushing the agent to run real commands and cite actual outputs instead of speculating:

```text
/poteto-mode Refactor payment retry handling.
Verify empirically: run typecheck, lint, integration tests against the real database,
and a property-based test over arbitrary retry counts. Include the exact command outputs
and runtime evidence in the PR description.
```

**Without `pstack`:**
Add a mandatory “Evidence package” section to `.github/pull_request_template.md` (command, exit code, runtime log or screenshot, edge cases) and fail CI when integration tests or the evidence sections are missing.

### 4. Copyable deterministic check

Two building blocks you can drop straight into a repository: (a) a property-based test that catches edge cases hand-written examples miss, and (b) a lightweight CI gate verifying that the PR carries structured evidence:

```ts
// tests/retry-policy.prop.test.ts — property-based invariant check
import { describe, expect, it } from 'vitest'
import fc from 'fast-check'
import { computeBackoffMs } from '../src/retry'

describe('computeBackoffMs invariants', () => {
  it('stays bounded and monotonic across arbitrary retry attempts and jitter', () => {
    fc.assert(
      fc.property(
        fc.integer({ min: 0, max: 50 }),
        fc.double({ min: 0, max: 1, noNaN: true }),
        (attempt, jitter) => {
          const ms = computeBackoffMs(attempt, jitter)
          expect(Number.isFinite(ms)).toBe(true)
          expect(ms).toBeGreaterThanOrEqual(100)
          expect(ms).toBeLessThanOrEqual(30_000)
        }
      )
    )
  })
})
```

```bash
# scripts/check-pr-evidence.sh — deterministic CI check on PR body
set -euo pipefail
PR_BODY="${PR_BODY:-}"
for section in "## Runtime evidence" "## CI gates" "## Edge cases"; do
  if ! printf '%s' "$PR_BODY" | grep -Fq "$section"; then
    echo "ERROR: missing required PR evidence section: $section" >&2
    exit 1
  fi
done
echo "OK: PR evidence package present."
```

### 5. Proof (red before / green after)

- **Red before the fix:** `check-pr-evidence.sh` exits `1` on a “should work” PR description, and the property test immediately surfaces a counterexample (e.g., `attempt = 40` producing `Infinity` or exceeding the `30_000 ms` cap).
- **Green after the fix:** `computeBackoffMs` clamps exponents before multiplying, the property test passes across 100 generated inputs, and the reviewer inspects three concrete evidence artifacts instead of guessing from a 1,000-line diff.

### 6. Anti-patterns, cost, and human role

- **Anti-pattern:** “evidence theater” — attaching a green screenshot of a mocked component that never touches the real data path, or accepting an agent’s claim “I verified it” without command output.
- **Boundary (when line-by-line human review stays mandatory):** authentication and authorization, cryptography, destructive database migrations, public API contracts, and billing/payments. In these domains, evidence **supplements** rather than replaces careful human code inspection.
- **Human role:** auditing whether the evidence actually proves the business invariant rather than a tautology tailored to the diff.

---

## Primary sources and context

- **Lauren Tan, AI Engineer Code Summit 2026:** [“All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — runtime verification, feature maps, and property-based UI testing (Bombadil).
- **Lauren Tan (`@poteto`) on X:** [using “empirical(ly)” in prompts](https://x.com/poteto/status/2127183911050690606) — steering agents toward empirical proof over guesswork.
- **Anthropic Engineering:** [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) and [Solving code review at Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/).
- **Ross Richardson (`@rossjrichardson` on X):** [Verification Is the Bottleneck](https://x.com/rossjrichardson/status/2130671422452510888) — analysis of verification in the `pstack` workflow.
