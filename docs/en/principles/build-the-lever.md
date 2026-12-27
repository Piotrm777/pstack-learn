---
title: "Build the Lever"
description: "The Build the Lever principle from pstack 0.15.51 — a short guide and the original documentation."
---

# Build the Lever

<span class="doc-tag">Principle · <code>principle-build-the-lever</code></span>

<GuideBox>

**Purpose.** Turns manual work into a small tool that performs the task or checks its result. A reviewer can run that tool again.

**When to use it.** For any non-trivial edit, migration, analysis, or check, even if the task occurs only once.

**What it gives you.** To change how an API is called, the agent first edits one file by hand. It then writes a script, checks it on the same file, and only then processes the rest.

</GuideBox>

## Original documentation

**Description:** Apply to any non-trivial work, not just bulk work: edits, migrations, analyses, checks. Build the tool that does it or proves it (codemod, script, generator, or a skill your subagents follow) instead of working by hand. The tool is the artifact a reviewer can rerun.

When the work isn't trivial, build the tool that does it (a codemod, script, generator, or rerunnable check) instead of doing it by hand. The bar is triviality, not repetition. Skip the tool only for a couple of obvious edits.

- Do the first unit by hand, then build the tool and prove it by rerunning it on that unit. Make it safe to rerun.
- A deterministic tool beats fan-out. When you do fan out, write the recipe, the verification contract, and the fences as one skill the delegates read and cannot edit.
- Applying this produces a file. No script, codemod, generator, or delegate skill in the diff means you didn't apply it. Commit it when the work outlives the session.
- Build the smallest script that does or proves the job, never a framework.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-build-the-lever/SKILL.md</div>

<<< @/sources/skills/principle-build-the-lever/SKILL.md {md}

</details>

See also: [Make Operations Idempotent](/en/principles/make-operations-idempotent), [Encode Lessons in Structure](/en/principles/encode-lessons-in-structure).
