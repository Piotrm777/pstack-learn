---
title: "no-comments"
description: "The no-comments tool skill from pstack 0.15.51 — a short guide and the original documentation."
---

# no-comments

<span class="doc-tag">Tool skill · <code>no-comments</code></span>

<GuideBox>

**Purpose.** Cleans up code comments with the help of the Comment Sicko subagent and removes the causes behind unnecessary comments.

**When to use it.** After finishing a change or when tidying code, if comments describe workarounds, repeat the code, or hide constraints that could be enforced automatically.

**What it gives you.** The agent assesses the subagent's report, applies accepted fixes within scope, and offers to encode constraints in types, tests, or CI checks. It finishes by reporting deletions, fixes, and open work.


**Why and at what cost.** See how to turn excuse comments into strict ESLint rules and types in [Turn rules into deterministic gates](/en/quality/deterministic-gates#path-3-slop-and-comments).

</GuideBox>

## Original documentation

**Description:** Spawn Comment Sicko, fix accepted findings, and offer encodings for claimed constraints.

Spawn Comment Sicko. Act on accepted findings.

Defer to Comment Sicko's fresh perspective.

### Scope

Use the caller's files or diff. Otherwise use the current diff against the base branch, default `main`, including the working tree.

### Steps

1. Spawn `Task` with `subagent_type: "comment-sicko"`. Pass the scope. Pick each subagent's reasoning level for the job, per the Subagents section of the **poteto-mode** skill. Do not restate its rules.
2. Inspect its report and diff. Reject application-code edits, scope escapes, exception-protected deletions, misstated `MUST KILL` reasons, and flags that treat kept intentional code as guilty. Reshape flags on our-code surprises stay actionable. Do not restore those comments. A keep survives only with proof it is about something we cannot change. Audit missed scoped lint and TypeScript suppressions. Correctness or safety suppressions stay actionable `MUST KILL`s. Restore deletions only with exact exceptions and scoped proof. Before accepting thin `IMPORTANT` or `do not remove` kills or keeps, trace their symbol or run `/why` on it. If a kill is ambiguous, do not restore. If a keep is refuted or still ambiguous, delete it. Revert and rerun one rejected report with the failure named. Reject a second, report it open, and fail `/no-comments`.
3. Fix trivial accepted flags directly by deleting a dead path, dropping a parameter, or using the real API. If any fix needs a shape, run `/architect` once for the accepted set and surrounding code. Stop at the sketch. Architect shapes. Step 4 implements.
4. Implement the smallest root-cause fix in scope. Remove every named workaround. If the root cause is out of scope, land the smallest in-scope fix and report the rest open. The **principle-fix-root-causes** and **principle-redesign-from-first-principles** skills guide intent only. Neither authorizes widening the fence nor fixing instances outside it. Never bolt on symptom guards.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before changing`. Leave keeps about things we cannot change. Offer the cheapest in-scope type, runtime, test, or CI lint. Wait for interactive approval. Unattended and eval require caller pre-approval. If approved, encode then delete. Otherwise delete, report the constraint open, and sketch out-of-scope work.
6. Report the deletion count, restored comments, reruns, architect sketch, fixes, encoding offers, encodings, unenforced constraints, and other open work.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/no-comments/SKILL.md</div>

<<< @/sources/skills/no-comments/SKILL.md {md}

</details>
