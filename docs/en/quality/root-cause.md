---
title: Stop quick fixes and wrong assumptions
description: Code quality paths 1 and 2 — how to stop symptom-patching and align intent before the first line of code, with deterministic checks for pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Stop quick fixes and wrong assumptions

<span class="doc-tag">Code Quality · Paths 1 &amp; 2 · <code>pstack 0.15.51</code></span>

<GuideBox>

**Problems this page solves.** The two most common sources of wasted agent work: (1) patching a visible symptom instead of the root cause, and (2) generating clean code that implements a misunderstood requirement.

**What you get.** Two concrete workflows with realistic bad diffs, exact `pstack 0.15.51` commands, plain tool-agnostic equivalents, and copyable tests and type contracts (red before, green after).

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

---

## Path 1: The agent patches the symptom (“quick fix”) and the bug comes back {#path-1-quick-fix}

### 1. Symptom and bad diff

Users report duplicate notifications after a webhook retry, or a form intermittently saving an empty date. Asked for a “quick fix,” the agent adds a defensive guard at the end of the pipeline instead of finding why the invalid state was created in the first place:

```diff
// BAD DIFF: hides the symptom instead of removing the root cause
 export async function sendOrderEmail(order: Order) {
+  if (!order.createdAt) return // quick fix: date is sometimes missing
+  if (recentCache.has(order.id)) return // quick fix: in-memory dedupe
+  recentCache.add(order.id)
   await mailer.send(order)
 }
```

After a process restart or across two server instances, the bug returns and corrupt records still reach storage and downstream reports.

### 2. Core thesis in two sentences

A quick fix hides an invalid state instead of eliminating it, so the same defect resurfaces in other consumers and makes future debugging harder. Shifting left means stopping the violation at the first boundary where the invariant breaks, before ten callers accumulate defensive workarounds.

### 3. Steps in `pstack` (0.15.51) and without the plugin

**In `pstack 0.15.51`:**
1. If the data flow is unfamiliar, start with [Understanding code](/en/guide/03-understand): run `/how` to trace the path from request ingestion to persistence.
2. Invoke [poteto-mode](/en/entry/poteto-mode) so it selects the [Bug fix](/en/playbooks/bug-fix) playbook and enforces [Fix Root Causes](/en/principles/fix-root-causes):

```text
/poteto-mode Retried webhook deliveries send duplicate emails.
Reproduce with an automated test first, identify the first place the invariant breaks,
then fix the root cause and verify. No defensive quick fixes in the mailer.
```

**Without `pstack`:**
Require a three-part PR contract: (a) a minimal failing automated reproduction, (b) a one-sentence root-cause statement citing file and line, and (c) the fix at the ingestion/persistence boundary (e.g., an idempotency key in the database rather than an in-memory cache) plus the passing test run.

### 4. Copyable deterministic check

Add an integration test (for example in Vitest) that replays the same webhook delivery ID and asserts the system invariant directly:

```ts
import { describe, expect, it } from 'vitest'
import { handleWebhook } from './webhook'

describe('webhook idempotency (root cause)', () => {
  it('processes the same deliveryId exactly once across retries', async () => {
    const payload = { deliveryId: 'evt_901', orderId: 'ord_42', createdAt: '2026-12-27T10:00:00Z' }

    const first = await handleWebhook(payload)
    const retry = await handleWebhook(payload)

    expect(first.status).toBe('processed')
    expect(retry.status).toBe('duplicate_ignored')
    expect(await countSentEmails('ord_42')).toBe(1)
  })
})
```

### 5. Proof (red before / green after)

- **Red before the fix:** `AssertionError: expected 2 to be 1` — proving the handler accepts the retry and queues a second email.
- **Green after the fix:** a unique constraint on `delivery_id` (or atomic `INSERT ... ON CONFLICT DO NOTHING`) blocks duplicates at the boundary; the test passes with zero defensive guards in `sendOrderEmail`.

### 6. Anti-patterns, cost, and human role

- **Anti-pattern:** adding `if (!x) return`, empty `catch {}` blocks, or `setTimeout` retries to make symptoms disappear. [Fix Root Causes](/en/principles/fix-root-causes) allows a guard only when the state it handles is genuinely valid in the domain.
- **Boundary:** during an active outage, a temporary mitigation can be a deliberate human operational call — provided it is paired with a tracked root-cause fix and regression test immediately after.
- **Human role:** deciding which states are valid domain states versus invariant violations that must fail fast.

---

## Path 2: The agent wrote working code, but not what you meant {#path-2-intent}

### 1. Symptom and bad diff

A developer writes a terse prompt (“add percentage cart discounts”). The agent edits 12 files, invents its own rounding rules, and applies the discount even below the minimum order threshold. The build is green and the agent’s own unit tests pass, yet business rules are violated:

```diff
// BAD DIFF: technically clean code implementing the wrong business assumption
 export function applyDiscount(totalCents: number, percent: number) {
-  return totalCents
+  // Agent assumption: stackable with any cart total without threshold checks
+  return Math.round(totalCents * (1 - percent / 100))
 }
```

### 2. Core thesis in two sentences

The most expensive agent failures rarely come from syntax; they come from silent assumptions filling in ambiguous requirements. Aligning terminology, scope, and edge cases before writing the first line of code costs a fraction of the tokens required to unwind a large misguided diff.

### 3. Steps in `pstack` (0.15.51) and without the plugin

**In `pstack 0.15.51`**, run the four-step alignment sequence before coding:
1. [in-your-own-words](/en/skills/in-your-own-words) — the agent restates the goal, constraints, and ambiguities before touching files.
2. [reframe](/en/skills/reframe) — translates the request into exact domain and engineering terms, surfacing hidden assumptions.
3. [sharpen](/en/skills/sharpen) — narrows the prompt into concrete acceptance criteria and edge cases (deeper, not broader).
4. [poteto-mode](/en/entry/poteto-mode) — executes implementation with an explicit verification target.

```text
/in-your-own-words We want percentage cart discounts that never apply below the
minimum order threshold and cannot stack with fixed coupons. List ambiguities before coding.
```

**Without `pstack`:**
Ask the agent for three artifacts before editing production code: (a) input/output type definitions, (b) a 4–6 row edge-case table (expected success vs. explicit rejection), and (c) zero file edits until you approve the table.

### 4. Copyable deterministic check

Turn the approved assumptions into a strict type contract and behavioral test ([Test Behavior, Not Implementation](/en/principles/test-behavior-not-implementation)):

```ts
import { describe, expect, it } from 'vitest'

export type DiscountPolicy =
  | { kind: 'percent'; value: number; minOrderCents: number }
  | { kind: 'fixed'; cents: number }

export type DiscountResult =
  | { ok: true; finalCents: number }
  | { ok: false; reason: 'below_minimum' | 'invalid_percent' }

describe('applyDiscount contract', () => {
  it('rejects percent discount when order is below minimum threshold', () => {
    const res = applyDiscount(4_000, { kind: 'percent', value: 15, minOrderCents: 5_000 })
    expect(res).toEqual({ ok: false, reason: 'below_minimum' })
  })

  it('rejects percent outside 1..90 range instead of clamping silently', () => {
    const res = applyDiscount(10_000, { kind: 'percent', value: 120, minOrderCents: 5_000 })
    expect(res).toEqual({ ok: false, reason: 'invalid_percent' })
  })
})
```

### 5. Proof (red before / green after)

- **Red before the fix:** TypeScript rejects untyped calls, and the test catches silent clamping or negative totals instead of `{ ok: false, reason: 'below_minimum' }`.
- **Green after the fix:** both tests pass, and the discriminated union forces every caller to handle rejection explicitly.

### 6. Anti-patterns, cost, and human role

- **Anti-pattern:** running the full four-skill sequence for trivial changes like fixing a typo or renaming a local variable — alignment overhead then exceeds the task itself.
- **Boundary:** use `in-your-own-words → reframe → sharpen` whenever a change touches business rules, public API contracts, permissions, or multiple modules.
- **Human role:** signing off on domain edge cases and trade-offs before code generation starts.

---

## Primary sources and context

- **Lauren Tan (`@poteto`), `pstack 0.15.51` repository:** [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack) (`bug-fix` playbook, `principle-fix-root-causes`, and the `in-your-own-words`, `reframe`, and `sharpen` skills).
- **Lauren Tan, AI Engineer Code Summit 2026:** [“All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — shifting defect detection left and grounding trust in deterministic checks.
- **Community compilation (unofficial `poteto.fyi`):** [Quick fixes considered harmful](https://poteto.fyi/en/prompts/quick-fixes-considered-harmful/) — summary of `@poteto`’s post on why symptom patches compound technical debt.
- **Stream notes on Lauren Tan’s workflow (`@0xaneri` on X):** [20 tips for working with coding agents](https://x.com/0xaneri/status/2132897573266772327) — including intent alignment before starting the coding loop.
