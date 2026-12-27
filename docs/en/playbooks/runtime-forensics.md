---
title: "Runtime forensics"
description: "The Runtime forensics playbook from pstack 0.15.51 — a short guide and the original documentation."
---

# Runtime forensics

<span class="doc-tag">Playbook · <code>runtime-forensics</code></span>

<GuideBox>

**Purpose.** Diagnoses a problem from data collected from a running process. The result is a documented diagnosis, not a fix.

**When to use it.** When a process uses CPU for no obvious reason, leaks memory, or displays visual glitches, and the problem can be observed while the program runs.

**What it gives you.** The agent collects a CPU profile, a memory snapshot, or a browser trace, identifies the specific function, and confirms the mechanism in the running process. Only then does the work move on to a fix.

</GuideBox>

## Original documentation

### Runtime forensics

**You own the diagnosis. Instrument the live process, don't theorize from source.** The deliverable is a cited diagnosis, not a fix.

1. Capture the live signal on the matching surface via the control skill: a CPU profile for a spinning process, a heap snapshot for a leak, a CDP trace for a visual glitch. A real artifact, not a guess.
2. Reduce the artifact to the smoking gun: the function on the hot path, the retainer chain from the leaked object to a GC root, the loop firing without input. Parse large artifacts in a subagent (the **guard-the-context-window** principle skill), keep the reduced finding in the main thread. Pick each subagent's reasoning level for the job, per the Subagents section.
3. Prove the mechanism before believing it. Inject instrumentation via CDP eval on the running process, or hotfix the live code without reloading, to confirm the hypothesis cheaply.
4. Map the finding back to source: file, symbol, the line that allocates or schedules.
5. Throughput checkpoint stays one line: `throughput checkpoint: n/a, read-only forensics`.

**Reply:** the signal captured, the reduced finding, how you proved the mechanism, the source location, artifact paths. No fix unless asked. Hand back to Bug fix or Perf once the cause is known.

## Raw source

<details class="source-doc">
<summary><span>Raw source file — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/runtime-forensics.md</div>

<<< @/sources/skills/poteto-mode/playbooks/runtime-forensics.md {md}

</details>

See also: [Trace forensics](/en/playbooks/trace-forensics), [Guard the Context Window](/en/principles/guard-the-context-window).
