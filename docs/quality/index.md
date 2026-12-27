---
title: Jaki masz problem?
description: Mapa diagnostyczna sekcji Inżynieria jakości — od codziennego problemu w pracy z agentem do deterministycznej kontroli w CI, modelu ryzyka i kuratorowanych źródeł dla pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Jaki masz problem?

<span class="doc-tag">Inżynieria jakości · Mapa diagnostyczna · 7 stron · <code>pstack 0.15.51</code></span>

<GuideBox>

**Po co jest ta sekcja.** Zamiast tłumaczyć mechanikę kolejnych plików wtyczki, prowadzi od konkretnego objawu z codziennej pracy programisty do wykonywalnej kontroli jakości (testu, typu, reguły lintera lub artefaktu CI), jasnych granic kosztu oraz właściwego zestawu poleceń w `pstack`.

**Zasada kwalifikacji.** Każda ścieżka kończy się deterministyczną kontrolą, która daje wynik czerwony na błędnym kodzie i zielony na poprawionym — albo jasno wskazuje granicę kosztu i bezpieczeństwa, przy której decyzję podejmuje człowiek.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

## Mapa objawów: od bólu w repozytorium do bramki w CI

Wybierz objaw, który najbardziej przypomina dzisiejszy problem w twoim pull requeście albo sesji z agentem:

| Objaw w codziennej pracy | Ścieżka jakości | Wejście w `pstack` (0.15.51) | Deterministyczna kontrola |
|---|---|---|---|
| **1. Agent łata objaw („quick fix”), a błąd wraca** w innym miejscu systemu | [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-1-quick-fix) | [Playbook Naprawa błędu](/playbooks/bug-fix), zasada [Usuwaj przyczyny problemów](/principles/fix-root-causes), [Rozumienie kodu](/guide/03-understand) | Test regresyjny reprodukujący przyczynę źródłową: czerwony przed zmianą, zielony po niej |
| **2. Agent napisał poprawny kod, ale nie to, o co chodziło** | [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-2-intencja) | [in-your-own-words](/skills/in-your-own-words) → [reframe](/skills/reframe) → [sharpen](/skills/sharpen) → [poteto-mode](/entry/poteto-mode) | Kontrakt typów lub test integracyjny z kryteriami akceptacji zapisany przed implementacją |
| **3. Kod działa, ale to rozwlekły slop i komentarze-wymówki** | [Zamień zasady w kontrole](/quality/deterministic-gates#sciezka-3-slop-i-komentarze) | [no-comments](/skills/no-comments) (subagent Comment Sicko), zasada [Minimalizuj obciążenie czytelnika](/principles/minimize-reader-load) | Reguła ESLint / AST w CI odrzucająca zakazane wzorce i komentarze-obejścia |
| **4. PR jest za duży na rzetelny review („LGTM”)** | [Przegląd dowodów zamiast przeglądu kodu](/quality/evidence-review#sciezka-4-przeglad-dowodow) | [Weryfikacja i wdrożenie](/guide/06-verify-and-ship), [create-verification-skill](/skills/create-verification-skill), `empirical(ly)` | Pakiet dowodowy w CI: typecheck, test własnościowy (property-based) i obowiązkowe sekcje dowodowe w PR |
| **5. Ten sam błąd wraca na review i przepalamy tokeny** na powtarzanie instrukcji | [Zamień zasady w kontrole](/quality/deterministic-gates#sciezka-5-powtarzajace-sie-bledy) | Zasada [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure), [correct](/skills/correct), ostrożne [interrogate](/skills/interrogate) | Nowy typ, reguła lintera lub test uruchamiany lokalnie przed kolejną pętlą agenta |

## Wszystkie strony sekcji „Inżynieria jakości”

- **[Odwrócona piramida zaufania](/quality/trust-pyramid)** — dlaczego AI generuje slop, metafora rwącej rzeki i ogrodu oraz pięciowarstwowa hierarchia barier jakości.
- **[Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause)** — Ścieżki 1 i 2: leczenie przyczyny źródłowej i uzgadnianie intencji przed pierwszą linią kodu.
- **[Zamień zasady w kontrole](/quality/deterministic-gates)** — Ścieżki 3 i 5: przełożenie powtarzających się uwag z review i komentarzy-wymówek na reguły lintera i typy.
- **[Przegląd dowodów zamiast przeglądu kodu](/quality/evidence-review)** — Ścieżka 4: ocena dużych pull requestów po artefaktach uruchomienia i testach własnościowych.
- **[Ekonomia, kontr-dane i bezpieczeństwo](/quality/limits-and-safety)** — kiedy weryfikacja agentowa się nie opłaca (`@LabubuNoBB`, Zach Lloyd, RELAI), granice TLA+/Lean 4 oraz model zagrożeń dla `pstack 0.15.51`.
- **[Źródła pierwotne i kontekst](/quality/sources)** — kuratorowana bibliografia 32 zweryfikowanych linków z podziałem na źródła pierwotne, kontekst branżowy i kompilacje nieoficjalne.
