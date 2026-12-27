---
title: "Przenieś wywołania i usuń stare API"
description: "Zasada Migrate Callers Then Delete Legacy APIs z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Przenieś wywołania i usuń stare API

<span class="doc-tag">Zasada · <code>principle-migrate-callers-then-delete-legacy-apis</code></span>

<GuideBox>

**Po co jest ta zasada.** Zapobiega długotrwałemu utrzymywaniu dwóch wersji tego samego wewnętrznego API. Po przejściu na nowe API stare zostaje usunięte.

**Kiedy jej użyć.** Gdy zmieniasz wewnętrzny interfejs, z którego nie korzystają zewnętrzni użytkownicy wymagający zgodności wstecznej.

**Co daje w praktyce.** Agent wprowadza nową funkcję pobierania klienta, zmienia wszystkie jej wywołania i testy, a w tej samej serii zmian usuwa starą funkcję.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas wprowadzania nowego wewnętrznego API, gdy nadal istnieją wywołania starego. Przenieś wywołania i usuń stare API w tej samej serii zmian zamiast zachowywać warstwy zgodności.

### Migrate Callers Then Delete Legacy APIs — przenieś wywołania i usuń stare API {#migrate-callers-then-delete-legacy-apis}

- Zaktualizuj testy, aby sprawdzały nowy kontrakt, i usuń testy, które chronią tylko szczegóły implementacji sprzed refaktoryzacji

**Kiedy to stosować:**
- Żaden użytkownik zewnętrzny nie zależy od zgodności wstecznej
- Projekt może przyjąć skoordynowane zmiany niekompatybilne wstecz
- Nowe API jest częścią upraszczania lub refaktoryzacji

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md</div>

<<< @/sources/skills/principle-migrate-callers-then-delete-legacy-apis/SKILL.md {md}

</details>

Zobacz też: [Refaktoryzacja](/playbooks/refactoring), [Działaj z myślą o wyniku](/principles/outcome-oriented-execution).
