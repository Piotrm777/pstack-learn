---
title: Turn rules into deterministic gates
description: Code quality paths 3 and 5 — how to eliminate bloated slop, excuse comments, and recurring code-review feedback using lint rules, types, and CI tests.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Turn rules into deterministic gates

<span class="doc-tag">Code Quality · Paths 3 &amp; 5 · <code>pstack 0.15.51</code></span>

<GuideBox>

**Problems this page solves.** Two recurring pains for teams working heavily with coding agents: (1) code that passes tests yet is bloated with excuse comments and redundant layers (“slop”), and (2) repeating the exact same review comments every week while burning time and tokens.

**What you get.** Ready-to-copy ESLint and TypeScript rules for CI, practical usage of [no-comments](/en/skills/no-comments), [correct](/en/skills/correct), and [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure), plus clear cost boundaries for LLM review.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

---

## Path 3: The code works, but it is bloated slop with excuse comments {#path-3-slop-and-comments}

### 1. Symptom and bad diff

The agent ships a working function, but fills it with comments narrating obvious lines or excusing fragile workarounds. On the next edit the code changes while the comment stays behind and misleads future humans and agents:

```diff
// BAD DIFF: an excuse comment substitutes for real enforcement
 export function syncBillingStatus(invoice: Invoice) {
+  // IMPORTANT: always call normalizeCurrency first or amount formatting breaks!
+  // Set status to paid
+  invoice.status = 'paid'
+  // hack: do not remove this line without checking the export module
+  return saveInvoice(invoice)
 }
```

### 2. Core thesis in two sentences

In a fast-moving repository (“code as a rushing river”), rules written only in prompts or `AGENTS.md` lose to model sampling variance across sessions. A comment warning callers not to misuse a function is usually a hidden invariant that belongs in a type, lint rule, or CI test.

### 3. Steps in `pstack` (0.15.51) and without the plugin

**In `pstack 0.15.51`:**
1. After implementation, run [no-comments](/en/skills/no-comments) — it spawns the Comment Sicko subagent to classify comments into noise, excuses, and unencoded constraints.
2. Apply [Minimize Reader Load](/en/principles/minimize-reader-load): remove unnecessary indirection and turn the constraint from the comment (such as normalized currency) into a type (`NormalizedInvoice`) or lint rule.

```text
/no-comments Audit the changed files on this branch. Remove comments that restate code,
and encode every stated constraint as a TypeScript type or ESLint rule.
```

**Without `pstack`:**
Add a strict ESLint rule in CI that blocks workaround comments and unused disable directives, and run `npm run lint` locally before opening a PR.

### 4. Copyable deterministic check

An ESLint flat config (`eslint.config.js`) that rejects workaround comments and unused `eslint-disable` directives while keeping an explicit allowlist for legitimate compiler or license annotations:

```js
// eslint.config.js — deterministic CI gate
export default [
  {
    rules: {
      'no-warning-comments': [
        'error',
        { terms: ['quick fix', 'hack', 'do not remove', 'workaround'], location: 'anywhere' }
      ],
      'no-restricted-syntax': [
        'error',
        {
          selector: "CallExpression[callee.property.name='toUpperCase'][callee.object.name='currency']",
          message: 'Use the NormalizedCurrency type from the money module instead of manual toUpperCase().'
        }
      ]
    },
    linterOptions: {
      reportUnusedDisableDirectives: 'error'
    }
  }
]
```

### 5. Proof (red before / green after)

- **Red before the fix:** `eslint src/billing.ts` exits with code `1` and `Unexpected 'hack' comment (no-warning-comments)` — blocking the pull request automatically in CI.
- **Green after the fix:** the function accepts `NormalizedInvoice` (the compiler enforces prior normalization), the excuse comment is gone, and both `eslint` and `tsc --noEmit` exit with `0`.

### 6. Anti-patterns, cost, and human role

- **Anti-pattern:** banning every comment blindly (for example stripping RFC references, subtle algorithm invariants, or external-API quirk explanations).
- **Boundary:** a good comment explains *why* an external constraint exists when the type system cannot express it; a bad comment narrates *what* the code does or begs readers to remember call ordering.
- **Human role:** curating a narrow, explicit allowlist of exceptions in the linter config.

---

## Path 5: The same mistake keeps returning and burns review tokens {#path-5-recurring-mistakes}

### 1. Symptom and bad diff

For the third time this week, reviewers leave the exact same comment on an agent PR (for instance, “do not import the database layer directly from UI components” or “every endpoint needs input schema validation”). Instead of blocking that defect class locally, the team keeps appending lines to prompts and running expensive multi-model reviews on every PR:

```diff
// BAD DIFF: presentation layer reaches straight into the database client
+import { db } from '../../infra/db'
 export function InvoiceSummaryCard({ id }: { id: string }) {
+  const row = db.query('SELECT * FROM invoices WHERE id = $1', [id])
   return renderCard(row)
 }
```

### 2. Core thesis in two sentences

Once you give the same correction a second time, the rule no longer belongs in prompt prose — it belongs in repository structure (a lint rule, import boundary, architectural test, or type). A deterministic check runs in milliseconds for zero tokens on every future change, unlike repeating LLM review loops.

In Lauren Tan’s talk at AI Engineer Code Summit 2026, her team using `pstack` reported **11,000 pull requests merged in one month (October 2026) with roughly a 0.5% revert rate** — with the important caveat that this came from a single product team already backed by enforceable architecture, lint rules, and automated verification (it should not be generalized to codebases lacking tests or module boundaries).

### 3. Steps in `pstack` (0.15.51) and without the plugin

**In `pstack 0.15.51`:**
1. Follow [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure): stop editing prompt text after the second occurrence of the same mistake.
2. Run [correct](/en/skills/correct) — it inspects recurring agent mistakes in the repository and turns each into an automated enforcement mechanism (lint rule, type, script, or test).
3. Reserve [interrogate](/en/skills/interrogate) (adversarial multi-model review) for high-risk changes (security, migrations, critical contracts), rather than using it to compensate for missing lint rules.

```text
/correct Agents imported infra/db directly inside ui/ for the third time.
Add a deterministic ESLint no-restricted-imports rule or test that blocks this locally and in CI.
```

**Without `pstack`:**
Adopt a “second occurrence” team rule: the second time the same review comment appears, the author or reviewer encodes a `no-restricted-imports` rule or architecture test in the same PR (or immediately after) so the defect class cannot recur.

### 4. Copyable deterministic check

An ESLint rule blocking direct infrastructure imports from the UI layer (runs locally, in the agent’s editor, and in CI for zero LLM tokens):

```js
// eslint.config.js — enforceable architecture boundaries
export default [
  {
    files: ['src/ui/**/*.{ts,tsx}'],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: ['**/infra/db*', '../infra/*', '../../infra/*'],
              message: 'UI code cannot import infra/db directly. Use a domain service from src/services/.'
            }
          ]
        }
      ]
    }
  }
]
```

### 5. Proof (red before / green after)

- **Red before the fix:** `eslint src/ui/InvoiceSummaryCard.tsx` fails with `'../../infra/db' import is restricted from being used by a pattern` and points directly to `src/services/` — giving the agent immediate actionable feedback on the first pass.
- **Green after the fix:** the component reads through `src/services/invoices.ts`, the linter exits `0`, and that entire class of review comments disappears.

### 6. Anti-patterns, cost, and human role

- **Anti-pattern:** substituting multi-model LLM reviews (`/interrogate` or repeated agent critiques) for missing deterministic linters — it increases token spend, slows iteration, and still cannot guarantee 100% consistency.
- **Boundary:** do not encode a brand-new lint rule on the first one-off slip; the “second occurrence” rule avoids over-engineering your lint setup.
- **Human role:** reviewing new CI rules so every error message clearly tells both humans and agents what to use instead.

---

## Primary sources and context

- **Lauren Tan, AI Engineer Code Summit 2026:** [“All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — the trust pyramid, replacing comments with lint rules, enforceable architecture, and the 11,000 PR / ~0.5% revert rate report.
- **Lauren Tan (`@poteto`) on X:** [“code as a rushing river” thread](https://x.com/poteto/status/2116191971714953262) — why agent rules must live in automated checks rather than prose.
- **Lauren Tan (`@poteto`), `pstack 0.15.51` repository:** [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack) (`no-comments`, `correct`, `interrogate`, `principle-encode-lessons-in-structure`, and `principle-minimize-reader-load`).
- **Community compilation (unofficial `poteto.fyi`):** [Ban comments and weed them out with /no-comments](https://poteto.fyi/en/prompts/ban-comments-and-weed-them-out-with-no-comments/) — background on the `/no-comments` workflow.
