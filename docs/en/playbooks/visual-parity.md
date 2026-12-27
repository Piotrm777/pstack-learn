---
title: "Visual parity"
description: "The Visual parity playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Visual parity

<span class="doc-tag">Playbook · <code>visual-parity</code></span>

<GuideBox>

**Purpose.** Ensures that a migrated component looks identical down to the pixel. Equivalence is measured by automatically comparing images.

**When to use it.** When you move an existing interface to another technology or align two implementations of the same view, and the appearance must not change.

**What it gives you.** Before making any change, the agent saves reference screenshots. It then migrates one component at a time and repeats the comparison until the difference disappears. It may not alter the reference to make a test pass.

</GuideBox>

## Original documentation

### Visual parity

**You own pixel-exact equivalence. The baseline is the spec. You do not touch it.** Equivalence is verified by image diff, not by eye.

1. Establish the baseline first, before any migration: a visual regression harness that screenshots the current component across its states, plus the target when matching two implementations. No baseline, no parity claim. A blocking prerequisite, not a follow-up.
2. Anti-shortcut clauses, stated and held: no harness modifications, no baseline tampering, no component restructuring to make a diff pass. If the baseline looks wrong, stop and ask, don't edit it.
3. Migrate one component at a time. Parallelize across worktrees, one owner per component (the **separate-before-serializing-shared-state** principle skill). Shared primitives migrate first as a blocking phase.
4. Verify each component against its baseline via image diff on the matching surface via the control skill. A nonzero diff is a fail. Investigate the pixel delta. `/loop` per component until the diff is zero.
5. Run **Opening a PR** per component or per safe batch.

**Reply:** components migrated, the diff result for each, the baseline harness location, what's left.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/visual-parity.md</div>

<<< @/sources/skills/poteto-mode/playbooks/visual-parity.md {md}

</details>

See also: [Separate Before Serializing Shared State](/en/principles/separate-before-serializing-shared-state), [Prove It Works](/en/principles/prove-it-works).
