---
title: What problem are you facing?
description: Diagnostic map for the Code Quality section — from a daily coding-agent symptom to a deterministic CI gate and the right pstack 0.15.51 playbook.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# What problem are you facing?

<span class="doc-tag">Code Quality · Diagnostic map · <code>pstack 0.15.51</code></span>

<GuideBox>

**Purpose of this section.** Instead of walking through plugin files one by one, this section starts from a concrete daily engineering symptom and leads to an executable quality gate (a test, type contract, lint rule, or CI artifact) paired with the right `pstack` workflow.

**Inclusion rule.** Every path here ends with a deterministic check that fails red on broken code and passes green on fixed code — or states the explicit cost boundary where a human must decide.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

## Symptom map: from repository pain to a CI gate

Pick the symptom that matches your current pull request or coding-agent session:

| Daily engineering symptom | Quality path | Entry point in `pstack` (0.15.51) | Deterministic check |
|---|---|---|---|
| **1. The agent patches the symptom (“quick fix”) and the bug comes back** elsewhere | [Stop quick fixes and wrong assumptions](/en/quality/root-cause#path-1-quick-fix) | [Bug fix playbook](/en/playbooks/bug-fix), [Fix Root Causes](/en/principles/fix-root-causes), [Understanding code](/en/guide/03-understand) | Regression test reproducing the root cause: red before the fix, green after |
| **2. The agent wrote working code, but not what you meant** | [Stop quick fixes and wrong assumptions](/en/quality/root-cause#path-2-intent) | [in-your-own-words](/en/skills/in-your-own-words) → [reframe](/en/skills/reframe) → [sharpen](/en/skills/sharpen) → [poteto-mode](/en/entry/poteto-mode) | Type contract or integration test encoding acceptance criteria before implementation |
| **3. The code works, but it is bloated slop with excuse comments** | [Turn rules into deterministic gates](/en/quality/deterministic-gates#path-3-slop-and-comments) | [no-comments](/en/skills/no-comments) (Comment Sicko subagent), [Minimize Reader Load](/en/principles/minimize-reader-load) | ESLint / AST rule in CI rejecting banned patterns and workaround comments |
| **4. The same mistake keeps returning in review and burns tokens** | [Turn rules into deterministic gates](/en/quality/deterministic-gates#path-5-recurring-mistakes) | [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure), [correct](/en/skills/correct), selective [interrogate](/en/skills/interrogate) | New type, lint rule, or test running locally before the next LLM loop |

## How to use these paths in a team

1. **Start from the symptom, not from plugin docs.** When a team sees recurring regressions or growing “do not touch” comments, open the matching path and copy the check into the repository.
2. **Verify the red → green proof.** A check only earns its keep when it actually fails on the bad diff first and turns green after the real fix without manual bypasses.
3. **Treat `pstack` as an accelerator, not a lock-in.** Each path includes both the `pstack 0.15.51` command flow and a plain, tool-agnostic equivalent — the CI gate protects the codebase regardless of which agent writes the code.

## Related sections of the guide

- [Four-layer architecture](/en/structure/architecture) — how `poteto-mode`, playbooks, principles, and skills fit into one workflow.
- [Official guide: Understanding code](/en/guide/03-understand) — how to demand code-backed evidence before editing.
- [Official guide: Verify and ship](/en/guide/06-verify-and-ship) — how to review runtime evidence instead of rubber-stamping large diffs.
