---
title: Źródła pierwotne i kontekst
description: Kuratorowana bibliografia 32 zweryfikowanych linków dla sekcji Inżynieria jakości — źródła pierwotne Lauren Tan i pstack, kontekst branżowy z kontr-danymi oraz kompilacje nieoficjalne.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Źródła pierwotne i kontekst

<span class="doc-tag">Inżynieria jakości · Kuratorowana bibliografia · 32 linki · <code>pstack 0.15.51</code></span>

<GuideBox>

**Po co jest ta strona.** Zbiera w jednym miejscu 32 zweryfikowane, publiczne adresy URL stojące za tezami sekcji *Inżynieria jakości* — bez powielania dziesięciu rozdziałów [Oficjalnego przewodnika](/guide/) i z wyraźnym rozdzieleniem źródeł pierwotnych od kompilacji społecznościowych.

**Zasada czystego pokoju (clean-room).** Wszystkie strony sekcji są autorskim opracowaniem opartym na poniższych źródłach, bez kopiowania cudzych artykułów ani slajdów. Każda kompilacja nieoficjalna jest jawnie oznaczona.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

## 1. Źródła pierwotne (Lauren Tan / `@poteto` i repozytorium `pstack`) — 14 linków

1. [All Code Is Slop (Except Mine) — Lauren Tan, AI Engineer Code Summit 2026 (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — główne wystąpienie o odwróconej piramidzie zaufania, regule lintera zamiast komentarzy i skali 11 000 PR / ~0,5% revert rate.
2. [AI Engineer Code Summit 2026 — oficjalny harmonogram](https://ai.engineer/code/2026/schedule) — potwierdzenie wystąpienia Lauren Tan na scenie głównej (11.11.2026).
3. [Repozytorium `pstack` w `cursor/plugins` (GitHub)](https://github.com/cursor/plugins/tree/main/pstack) — kod źródłowy wtyczki `pstack 0.15.51` (licencja MIT).
4. [Oficjalny rozdział `07-overnight.md` w repozytorium `pstack`](https://github.com/cursor/plugins/blob/main/pstack/docs/guide/07-overnight.md) — praca nocna i uruchamianie pętli w izolacji.
5. [PR #1366 w `cursor/plugins`: obsługa dowodów Lean 4 w `/statechart`](https://github.com/cursor/plugins/pull/1366) — rozszerzenie weryfikacji formalnej w `pstack`.
6. [`@poteto` na X: The Complete Guide to pstack (część 1)](https://x.com/poteto/status/2094457600259842065) — wprowadzenie autorki do filozofii i struktury `pstack`.
7. [`@poteto` na X: The Complete Guide to pstack (część 2)](https://x.com/poteto/status/2097732320606507506) — druga część przewodnika autorki o zaawansowanych przepływach pracy.
8. [`@poteto` na X: „kod jak rwąca rzeka”](https://x.com/poteto/status/2116191971714953262) — teza o zamianie zasad tekstowych w automatyczne kontrole.
9. [`@poteto` na X: granice metod formalnych (TLA+ / Lean 4)](https://x.com/poteto/status/2118416074601545968) — dowód formalny potwierdza zgodność ze specyfikacją, nie brak błędów w całym produkcie.
10. [`@poteto` na X: „empirical(ly)” w promptach](https://x.com/poteto/status/2127183911050690606) — wymuszanie empirycznego sprawdzania zamiast zgadywania.
11. [`@poteto` na X: kulisy gry `tibo.dog` (~1150 PR w 4 dni, lint za każdy błąd, TLA+)](https://x.com/poteto/status/2117043478140276847) — praktyczny przykład pętli weryfikacji w projekcie budowanym z agentami.
12. [`@poteto` na X: slajdy i podsumowanie wystąpienia AI Engineer](https://x.com/poteto/status/2118017093677494706) — kontekst wyników zespołu i wydajności aplikacji.
13. [Wystąpienie i rozmowa z Lauren Tan o software factories (YouTube)](https://youtu.be/7_kbBlaCQ9k) — rozszerzenie tematów pętli zaufania i automatyzacji.
14. [`@poteto` na X: refleksja o pracy z agentami w skali zespołu](https://x.com/poteto/status/2123159537016533493) — praktyczne wnioski z codziennej pracy nad kodem.

## 2. Kontekst branżowy, kontr-dane i bezpieczeństwo — 12 linków

15. [`@LabubuNoBB` na X: 108 kontrolowanych przebiegów Codex z i bez `pstack`](https://x.com/LabubuNoBB/status/2118012147334832265) — niezależny benchmark pass rate i kosztu tokenów.
16. [Zach Lloyd (`@zachlloydtweets`) na X: przegląd adwersarialny (+140% kosztu, +7,5% jakości)](https://x.com/zachlloydtweets/status/2118519684387512450) — twarde dane ekonomiczne z wewnętrznej „fabryki” Warp.
17. [RELAI (`@VoltableCom`) na X: 6 popularnych zestawów skilli vs brak skilli](https://x.com/VoltableCom/status/2133642402074423596) — badanie 15 prawdziwych błędów w trzech środowiskach agentowych.
18. [Andrey Rybka, AI Engineer: prawdziwe ataki na agentów AI (YouTube)](https://www.youtube.com/watch?v=5O6jLtoeKrg) — praktyczny przegląd wektorów ataku i obrony agentów kodujących.
19. [Anthropic Engineering: Solving code review at Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/) — jak zespoły radzą sobie ze skalą review generowanego przez AI.
20. [Anthropic Engineering: How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) — niezależne spojrzenie na pętle weryfikacji i testy.
21. [Ross Richardson (`@rossjrichardson`) na X: Verification Is the Bottleneck](https://x.com/rossjrichardson/status/2130671422452510888) — analiza roli weryfikacji w metodologii `pstack`.
22. [`@cu30rry_` na X: 4 sposoby na zmniejszenie zużycia tokenów w `pstack`](https://x.com/cu30rry_/status/2116156666643145042) — praktyczna optymalizacja subagentów i paneli.
23. [Rick Hightower (Medium): Skill Packs vs Platform Primitives](https://medium.com/@richardhightower/skill-packs-vs-platform-primitives-a677d894286e) — porównanie `pstack` z innymi zestawami skilli i prymitywami platformy.
24. [Flavio Copes: omówienie `pstack`](https://flaviocopes.com/pstack/) — niezależne wprowadzenie programisty do ekosystemu `pstack`.
25. [`@0xaneri` na X: 20 wskazówek ze streamu Lauren Tan](https://x.com/0xaneri/status/2132897573266772327) — notatki z praktycznej sesji kodowania na żywo.
26. [Red Hat Product Security: `prodsec-skills` (GitHub)](https://github.com/RedHatProductSecurity/prodsec-skills) — otwarty przykład skilli zorientowanych na bezpieczeństwo oprogramowania.

## 3. Kompilacje nieoficjalne i warianty społecznościowe — 6 linków

> **Uwaga:** poniższe serwisy i repozytoria są niezależnymi opracowaniami społeczności, niepowiązanymi z Lauren Tan ani zespołem Cursor. Traktuj je jako indeksy pomocnicze, a nie źródła pierwotne.

27. [`poteto.fyi` (wersja angielska — nieoficjalna kompilacja społeczności)](https://poteto.fyi/en/) — katalog wpisów, artykułów i wystąpień Lauren Tan.
28. [`poteto.fyi`: Loops You Can Trust (opracowanie społecznościowe)](https://poteto.fyi/en/articles/loops-you-can-trust/) — skrót koncepcji wąskiego gardła weryfikacji.
29. [`poteto.fyi`: Quick fixes considered harmful (opracowanie społecznościowe)](https://poteto.fyi/en/prompts/quick-fixes-considered-harmful/) — skrót wpisu o szkodliwości łatania objawów.
30. [`poteto.fyi`: Ban comments and weed them out with /no-comments (opracowanie społecznościowe)](https://poteto.fyi/en/prompts/ban-comments-and-weed-them-out-with-no-comments/) — kontekst powstania skilla `/no-comments`.
31. [`michael-denyer/pstack-claude` (GitHub)](https://github.com/michael-denyer/pstack-claude) — społecznościowa adaptacja `pstack` dla Claude Code.
32. [`t3dotgg/tstack` (GitHub)](https://github.com/t3dotgg/tstack) — wariant zestawu skilli inspirowany architekturą `pstack`.
