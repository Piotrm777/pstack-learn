---
title: Primary sources and context
description: Curated bibliography of 32 verified links for the Code Quality section — Lauren Tan and pstack primary sources, industry context and counter-evidence, and unofficial community compilations.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Primary sources and context

<span class="doc-tag">Code Quality · Curated bibliography · 32 links · <code>pstack 0.15.51</code></span>

<GuideBox>

**Purpose of this page.** Collects 32 verified public URLs behind the *Code Quality* section in one place — without duplicating the ten chapters of the [Official guide](/en/guide/), and with a clear separation between primary sources and community compilations.

**Clean-room standard.** Every page in this section is original writing grounded in the sources below, with zero copied articles or slide decks. Unofficial community compilations are explicitly labeled.

**Verification metadata.** Verified against `pstack 0.15.51` · last verified: `2026-12-27`.

</GuideBox>

## 1. Primary sources (Lauren Tan / `@poteto` and the `pstack` repository) — 14 links

1. [All Code Is Slop (Except Mine) — Lauren Tan, AI Engineer Code Summit 2026 (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — keynote on the inverted pyramid of trust, lint rules over comments, and 11,000 PRs / ~0.5% revert rate.
2. [AI Engineer Code Summit 2026 — official schedule](https://ai.engineer/code/2026/schedule) — main-stage talk listing (2026-11-11).
3. [`pstack` repository in `cursor/plugins` (GitHub)](https://github.com/cursor/plugins/tree/main/pstack) — upstream source of `pstack 0.15.51` (MIT license).
4. [Official `07-overnight.md` guide in `pstack`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) — running autonomous overnight loops safely.
5. [PR #1366 in `cursor/plugins`: Lean 4 proof compilation in `/statechart`](https://github.com/cursor/plugins/pull/1366) — formal verification support in `pstack`.
6. [`@poteto` on X: The Complete Guide to pstack (Part 1)](https://x.com/poteto/status/2094457600259842065) — author’s introduction to `pstack` philosophy and structure.
7. [`@poteto` on X: The Complete Guide to pstack (Part 2)](https://x.com/poteto/status/2097732320606507506) — second part covering advanced workflows.
8. [`@poteto` on X: “code as a rushing river”](https://x.com/poteto/status/2116191971714953262) — why prose rules must become automated checks.
9. [`@poteto` on X: limits of formal methods (TLA+ / Lean 4)](https://x.com/poteto/status/2118416074601545968) — formal proofs verify spec conformance, not absence of product bugs.
10. [`@poteto` on X: using “empirical(ly)” in prompts](https://x.com/poteto/status/2127183911050690606) — nudging agents toward empirical runtime proof.
11. [`@poteto` on X: building `tibo.dog` (~1,150 PRs in 4 days, lint per bug, TLA+)](https://x.com/poteto/status/2117043478140276847) — practical verification loop in an agent-built project.
12. [`@poteto` on X: AI Engineer talk slides and summary](https://x.com/poteto/status/2118017093677494706) — context on team throughput and application performance.
13. [Talk and Q&A with Lauren Tan on software factories (YouTube)](https://youtu.be/7_kbBlaCQ9k) — deeper dive into trust loops and automation.
14. [`@poteto` on X: notes on scaling coding agents across a team](https://x.com/poteto/status/2123159537016533493) — field observations from daily engineering work.

## 2. Industry context, counter-evidence, and security — 12 links

15. [`@LabubuNoBB` on X: 108 controlled Codex runs with and without `pstack`](https://x.com/LabubuNoBB/status/2118012147334832265) — independent pass-rate and token-spend benchmark.
16. [Zach Lloyd (`@zachlloydtweets`) on X: adversarial review (+140% cost, +7.5% quality)](https://x.com/zachlloydtweets/status/2118519684387512450) — empirical economics from Warp’s internal workflow.
17. [RELAI (`@VoltableCom`) on X: 6 popular skill packs vs. no skills](https://x.com/VoltableCom/status/2133642402074423596) — 15 real bugs across three coding-agent harnesses.
18. [Andrey Rybka, AI Engineer: real-world attacks on AI agents (YouTube)](https://www.youtube.com/watch?v=5O6jLtoeKrg) — practical overview of attack vectors and defenses for coding agents.
19. [Anthropic Engineering: Solving code review at Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/) — handling AI-scale pull request review.
20. [Anthropic Engineering: How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) — independent perspective on verification loops and testing.
21. [Ross Richardson (`@rossjrichardson`) on X: Verification Is the Bottleneck](https://x.com/rossjrichardson/status/2130671422452510888) — analysis of verification in the `pstack` workflow.
22. [`@cu30rry_` on X: 4 ways to reduce token usage in `pstack`](https://x.com/cu30rry_/status/2116156666643145042) — practical tuning for subagents and multi-agent panels.
23. [Rick Hightower (Medium): Skill Packs vs Platform Primitives](https://medium.com/@richardhightower/skill-packs-vs-platform-primitives-a677d894286e) — comparing `pstack` with other skill packs and platform primitives.
24. [Flavio Copes: overview of `pstack`](https://flaviocopes.com/pstack/) — independent developer walkthrough of `pstack`.
25. [`@0xaneri` on X: 20 tips from Lauren Tan’s livestream](https://x.com/0xaneri/status/2132897573266772327) — notes from a live coding session with agents.
26. [Red Hat Product Security: `prodsec-skills` (GitHub)](https://github.com/RedHatProductSecurity/prodsec-skills) — open-source example of security-oriented agent skills.

## 3. Unofficial community compilations and variants — 6 links

> **Note:** The sites and repositories below are independent community efforts unaffiliated with Lauren Tan or Cursor. Use them as secondary indexes rather than primary sources.

27. [`poteto.fyi` (English — unofficial community compilation)](https://poteto.fyi/en/) — catalog of Lauren Tan’s posts, articles, and talks.
28. [`poteto.fyi`: Loops You Can Trust (community summary)](https://poteto.fyi/en/articles/loops-you-can-trust/) — summary of verification as the bottleneck.
29. [`poteto.fyi`: Quick fixes considered harmful (community summary)](https://poteto.fyi/en/prompts/quick-fixes-considered-harmful/) — summary of why symptom patches compound debt.
30. [`poteto.fyi`: Ban comments and weed them out with /no-comments (community summary)](https://poteto.fyi/en/prompts/ban-comments-and-weed-them-out-with-no-comments/) — background on the `/no-comments` skill.
31. [`michael-denyer/pstack-claude` (GitHub)](https://github.com/michael-denyer/pstack-claude) — community adaptation of `pstack` for Claude Code.
32. [`t3dotgg/tstack` (GitHub)](https://github.com/t3dotgg/tstack) — community skill pack inspired by `pstack`.
