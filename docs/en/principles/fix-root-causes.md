---
title: Fix Root Causes
description: The Fix Root Causes principle from pstack 0.15.51 — a short guide and the original documentation.
---

# Fix Root Causes

<span class="doc-tag">Principle · <code>principle-fix-root-causes</code></span>

<GuideBox>

**Purpose.** This principle directs the agent to where a problem actually starts. The place where a user sees an error is often only the end of a chain of events.

**When to use it.** When debugging, especially if the first proposed fix is to add a condition, retry an operation, or ignore an error.

**What it gives you.** Suppose a report sometimes shows an empty date. Hiding the empty field in the report removes the symptom. This principle requires finding out why the date is empty, correcting the source, and checking other places that use the same data.


**Why and at what cost.** See the full path from a recurring bug to a CI idempotency test in [Stop quick fixes and wrong assumptions](/en/quality/root-cause#path-1-quick-fix).

</GuideBox>

## Original documentation

**Description:** Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.

<!--@include: ../../sources/fix-root-causes.md{9,}-->

<SourceDoc name="fix-root-causes" />

This principle complements the [Bug fix](/en/playbooks/bug-fix) playbook.
