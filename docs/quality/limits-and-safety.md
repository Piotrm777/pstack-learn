---
title: Ekonomia, kontr-dane i bezpieczeństwo
description: Kiedy ciężka weryfikacja agentowa się nie opłaca, niezależne kontr-dane (@LabubuNoBB, Zach Lloyd, RELAI), granice TLA+/Lean 4 oraz model zagrożeń i nota bezpieczeństwa dla pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Ekonomia, kontr-dane i bezpieczeństwo

<span class="doc-tag">Inżynieria jakości · Granice i bezpieczeństwo · <code>pstack 0.15.51</code></span>

<GuideBox>

**Po co jest ta strona.** Równoważy entuzjazm wokół zestawów skilli twardymi kontr-danymi o kosztach tokenów, realnych granicach metod formalnych (TLA+ / Lean 4) oraz ponadczasowym modelem zagrożeń przy uruchamianiu agentów kodujących.

**Kluczowa zasada.** Zestaw skilli i wielomodelowa weryfikacja są inwestycją o mierzalnym koszcie — w prostych, dobrze określonych zadaniach potrafią obniżyć efektywność zamiast ją podnieść, a bez izolacji środowiska mogą zwiększyć powierzchnię ataku.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

## Kontr-dane i ekonomia weryfikacji: kiedy `pstack` się nie opłaca

Publiczne benchmarki i niezależne testy z końca 2026 roku pokazują wyraźnie, że narzut skilli oraz wieloagentowych pętli weryfikacji nie jest darmowy. Każdą liczbę poniżej warto czytać razem z jej próbą i ograniczeniami uogólniania:

| Źródło (data) | Próba i metodologia | Wynik | Ograniczenia i wniosek praktyczny |
|---|---|---|---|
| **`@LabubuNoBB`** (5.11.2026) | 108 kontrolowanych przebiegów Codex na 12 zamrożonych przypadkach (bez `pstack`, z `pstack` bez wymuszenia, z wymuszonym `poteto-mode`) | Pass rate: **36/36**, **35/36**, **34/36** (brak istotnej poprawy), wyższe zużycie tokenów i mniej testów | Mała próba zamkniętych zadań; potwierdza jednak, że dla prostych, jednoznacznych bugów ciężka orkiestracja nie daje zysku jakościowego |
| **Zach Lloyd / Warp** (6.11.2026) | Pomiar przeglądu adwersarialnego kodu w wewnętrznym zestawie zadań „fabryki” Warp | Ok. **+140% kosztu** przy ok. **+7,5% poprawy jakości** | Konkretny zestaw zadań jednego zespołu; pokazuje, że [interrogate](/skills/interrogate) opłaca się tylko w zmianach wysokiego ryzyka, nie na każdym PR |
| **RELAI** (`@VoltableCom`, 19.12.2026) | 6 popularnych zestawów skilli przetestowanych na 15 prawdziwych błędach w Claude Code, Codex i Antigravity | W **18 z 24 par** agent dostarczył mniej poprawek gotowych do merge niż bez skilli, zwykle zużywając więcej tokenów | Niewielka liczba zadań (15 bugów); mocny sygnał ostrzegawczy przed bezkrytycznym ładowaniem pełnych paczek instrukcji do każdego zadania |
| **Cindy Sridharan** (cyt. przez Lauren Tan, 11.11.2026) | Podział dziennego budżetu tokenów w produkcyjnym zespole korzystającym z agentów | Ok. **70% tokenów** na weryfikację i sprawdzanie poprawek, **20–30%** na samo pisanie kodu | Dotyczy dojrzałej pętli weryfikacji; potwierdza, że główny koszt przenosi się z generowania kodu na jego sprawdzanie |

### Prosta reguła decyzji o koszcie (budżet tokenów)

- **Użyj lekkiej ścieżki (bez pełnego `poteto-mode` i bez `interrogate`):** dla poprawek jednoplikowych, zmian stylów, prostych refaktoryzacji z istniejącym pełnym pokryciem testami.
- **Użyj pełnej sekwencji i weryfikacji empirycznej:** dla nowych funkcji wielomodułowych, błędów o niejasnej przyczynie źródłowej i zmian w krytycznych ścieżkach biznesowych.
- **Ograniczaj liczbę subagentów i paneli:** jak zauważa `@cu30rry_`, głównym pożeraczem tokenów w `pstack` są wielokrotne równoległe przebiegi (panele / `arena` / `interrogate`).

## Realne granice metod formalnych (TLA+ i Lean 4)

W `pstack 0.15.51` skill [statechart](/skills/statechart) pozwala sprawdzać modele TLA+ (TLC) oraz kompilować dowody Lean 4 (wprowadzone w PR #1366). Sama autorka `pstack` studzi jednak nadmierne oczekiwania:

- **Co dowód formalny daje:** gwarantuje, że dany model spełnia zapisane w specyfikacji niezmienniki (np. brak zakleszczenia w maszynie stanów kolejki albo brak podwójnego przejścia stanu płatności).
- **Czego dowód formalny NIE daje:** nie dowodzi, że sama specyfikacja odpowiada oczekiwaniom biznesowym, ani że kod produkcyjny w TypeScript/SQL jest w 100% izomorficzny z modelem TLA+.
- **Kiedy warto:** krytyczne maszyny stanów, protokoły rozproszone, kolejki z ponowieniami, rozliczenia finansowe. **Kiedy nie warto:** zwykły CRUD, formularze UI i proste integracje — tam lepiej sprawdzą się typy i testy integracyjne.

## Ponadczasowy model zagrożeń i nota bezpieczeństwa dla `pstack 0.15.51`

Jak pokazuje wystąpienie Andreya Rybki na AI Engineer o realnych atakach na agentów kodujących, głównym ryzykiem w pracy z agentami nie jest sam język promptu, lecz połączenie **niezaufanych danych wejściowych** (treści issue, komentarzy w PR, zależności npm, stron WWW) z **uprawnieniami narzędzi** (powłoka, dostęp do sekretów, zapis plików, git push).

### Cztery twarde zasady bezpieczeństwa (niezależne od wersji wtyczki)

1. **Dane z repozytorium i sieci to dane, nigdy instrukcje.** Zgłoszenie w trackerze, komentarz w kodzie lub log błędu mogą zawierać wstrzyknięcie promptu (*prompt injection*) próbujące wymusić uruchomienie polecenia albo odczyt sekretów.
2. **Izolacja środowiska (sandbox) przed pracą autonomiczną.** Uruchamiając [Pracę nocną](/guide/07-overnight) lub [Automatyzację Benny](/benny/), izoluj agenta w kontenerze/VM bez dostępu do produkcyjnych kluczy, prywatnych tokenów i szerokiego zapisu w sieci.
3. **Zasada najmniejszych uprawnień dla tokenów i narzędzi.** Agent pracujący nad branch feature nie potrzebuje uprawnień do scalania z `main`, publikowania pakietów ani odczytu zmiennych środowiskowych spoza niezbędnego minimum.
4. **Kontrola pochodzenia i wersji skilli.** Traktuj zewnętrzne skille jak kod wykonywalny: przypinaj konkretny commit lub wersję (`pstack 0.15.51`) i przeglądaj diff przed aktualizacją.

### Nota bezpieczeństwa dla `pstack 0.15.51`

`pstack 0.15.51` jest zestawem instrukcji w Markdownie — sam nie stanowi warstwy izolacji systemu operacyjnego ani zapory sieciowej. Egzekwowanie uprawnień, blokowanie niepożądanych poleceń powłoki i ochrona sekretów muszą zawsze leżeć po stronie środowiska uruchomieniowego (sandbox, reguły zatwierdzania w IDE/CLI, uprawnienia tokenów CI). W niniejszym przewodniku celowo nie publikujemy szczegółów niezałatanych podatności — koncentrujemy się na trwałych barierach obronnych, które chronią zespół niezależnie od konkretnego wydania.

## Źródła pierwotne i kontekst

- **`@LabubuNoBB` na X:** [108 kontrolowanych przebiegów Codex z i bez `pstack`](https://x.com/LabubuNoBB/status/2118012147334832265).
- **Zach Lloyd (`@zachlloydtweets`) na X:** [pomiar kosztu i jakości przeglądu adwersarialnego (+140% kosztu, +7,5% jakości)](https://x.com/zachlloydtweets/status/2118519684387512450).
- **RELAI (`@VoltableCom`) na X:** [porównanie 6 zestawów skilli vs praca bez skilli na 15 błędach](https://x.com/VoltableCom/status/2133642402074423596).
- **Lauren Tan (`@poteto`) na X:** [o granicach metod formalnych](https://x.com/poteto/status/2118416074601545968) oraz [PR #1366 (Lean 4 w `/statechart`)](https://github.com/cursor/plugins/pull/1366).
- **Andrey Rybka, AI Engineer:** [prawdziwe ataki na agentów AI (YouTube)](https://www.youtube.com/watch?v=5O6jLtoeKrg).
- **`@cu30rry_` na X:** [4 sposoby na zmniejszenie zużycia tokenów w `pstack`](https://x.com/cu30rry_/status/2116156666643145042).
