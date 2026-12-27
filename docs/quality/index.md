---
title: Jaki masz problem?
description: Mapa diagnostyczna sekcji Inżynieria jakości — od codziennego problemu w pracy z agentem do deterministycznej kontroli w CI i właściwego playbooka pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Jaki masz problem?

<span class="doc-tag">Inżynieria jakości · Mapa diagnostyczna · <code>pstack 0.15.51</code></span>

<GuideBox>

**Po co jest ta sekcja.** Zamiast tłumaczyć mechanikę kolejnych plików wtyczki, prowadzi od konkretnego objawu z codziennej pracy programisty do wykonywalnej kontroli jakości (testu, typu, reguły lintera lub artefaktu CI) oraz właściwego zestawu poleceń w `pstack`.

**Zasada kwalifikacji.** Każda ścieżka opisana w tej sekcji kończy się deterministyczną kontrolą, która daje wynik czerwony na błędnym kodzie i zielony na poprawionym — albo jasno wskazuje granicę kosztu i moment, w którym decyzję musi podjąć człowiek.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

## Mapa objawów: od bólu w repozytorium do bramki w CI

Wybierz objaw, który najbardziej przypomina dzisiejszy problem w twoim pull requeście albo sesji z agentem:

| Objaw w codziennej pracy | Ścieżka jakości | Wejście w `pstack` (0.15.51) | Deterministyczna kontrola |
|---|---|---|---|
| **1. Agent łata objaw („quick fix”), a błąd wraca** w innym miejscu systemu | [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-1-quick-fix) | [Playbook Naprawa błędu](/playbooks/bug-fix), zasada [Usuwaj przyczyny problemów](/principles/fix-root-causes), [Rozumienie kodu](/guide/03-understand) | Test regresyjny reprodukujący przyczynę źródłową: czerwony przed zmianą, zielony po niej |
| **2. Agent napisał poprawny kod, ale nie to, o co chodziło** | [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-2-intencja) | [in-your-own-words](/skills/in-your-own-words) → [reframe](/skills/reframe) → [sharpen](/skills/sharpen) → [poteto-mode](/entry/poteto-mode) | Kontrakt typów lub test integracyjny z kryteriami akceptacji zapisany przed implementacją |
| **3. Kod działa, ale to rozwlekły slop i komentarze-wymówki** | [Zamień zasady w kontrole](/quality/deterministic-gates#sciezka-3-slop-i-komentarze) | [no-comments](/skills/no-comments) (subagent Comment Sicko), zasada [Minimalizuj obciążenie czytelnika](/principles/minimize-reader-load) | Reguła ESLint / AST w CI odrzucająca zakazane wzorce i komentarze-obejścia |
| **4. Ten sam błąd wraca na review i przepalamy tokeny** na powtarzanie instrukcji | [Zamień zasady w kontrole](/quality/deterministic-gates#sciezka-5-powtarzajace-sie-bledy) | Zasada [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure), [correct](/skills/correct), ostrożne [interrogate](/skills/interrogate) | Nowy typ, reguła lintera lub test uruchamiany lokalnie przed kolejną pętlą agenta |

## Jak korzystać ze ścieżek w zespole

1. **Zacznij od objawu, nie od dokumentacji narzędzia.** Jeśli zespół widzi powracające błędy albo rosnącą liczbę komentarzy „nie ruszać”, otwórz właściwą ścieżkę i skopiuj kontrolę do lokalnego repozytorium.
2. **Sprawdź dowód czerwony → zielony.** Kontrola ma realną wartość dopiero wtedy, gdy najpierw nie przechodzi na wadliwym diffie, a po naprawie przechodzi bez ręcznych wyjątków.
3. **Traktuj `pstack` jako przyspieszacz, nie warunek.** Każda ścieżka zawiera zarówno przebieg z użyciem komend `pstack 0.15.51`, jak i równoważny wariant bez wtyczki — sama bramka w CI działa niezależnie od wybranego agenta.

## Powiązane części przewodnika

- [Architektura czterech warstw](/structure/architecture) — jak `poteto-mode`, playbooki, zasady i skille współpracują w jednym zadaniu.
- [Oficjalny przewodnik: Rozumienie kodu](/guide/03-understand) — jak wymusić na agencie dowody z kodu przed edycją.
- [Oficjalny przewodnik: Weryfikacja i wdrożenie](/guide/06-verify-and-ship) — jak zbierać dowody działania zamiast polegać na ręcznym przeglądzie każdej linii.
