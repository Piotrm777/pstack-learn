---
title: Odwrócona piramida zaufania
description: "Dlaczego agenci AI generują slop, metafora rwącej rzeki i ogrodu oraz pięciowarstwowa hierarchia zaufania: od kodu i typów po przegląd przez człowieka."
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Odwrócona piramida zaufania

<span class="doc-tag">Inżynieria jakości · Fundamenty · <code>pstack 0.15.51</code></span>

<GuideBox>

**Po co jest ta strona.** Wyjaśnia inżynierskie uzasadnienie stojące za `pstack`: dlaczego same dłuższe prompty nie zatrzymają degradacji kodu i w jakiej kolejności budować bariery jakości, zanim zautomatyzujesz pętlę agentów.

**Kluczowa zasada.** Jakość kodu generowanego przez agentów zależy znacznie bardziej od tego, na co pozwala samo repozytorium (architektura, typy, lint, testy), niż od tego, jak elegancko napisano instrukcję w `AGENTS.md`.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

## Dlaczego agenci generują „slop” (papki kodu)

Agent programistyczny jest wzmacniaczem istniejącego stanu repozytorium. Gdy w kodzie widzi skróty, niekonsekwentne granice modułów i komentarze-wymówki, traktuje je jako lokalną normę („tak się tutaj pisze”) i powiela je w skali dziesiątek lub setek zmian dziennie.

Lauren Tan w wystąpieniu *„All Code Is Slop (Except Mine)”* na AI Engineer Code Summit 2026 opisuje tę dynamikę dwiema metaforami:
- **Kod jak ogród:** barierki architektoniczne i reguły kompilatora są betonowym fundamentem, wokół którego rośnie nowy kod; nieusunięte obejścia rozchodzą się po repozytorium jak chwasty.
- **Kod jak rwąca rzeka:** przy wysokim tempie zmian (np. przejście z 3 przeglądanych PR dziennie do kilkuset) reguła zapisana wyłącznie w prompcie przegrywa z wariancją statystyczną modelu. Trwałe pozostają wyłącznie ograniczenia wbudowane w strukturę i CI.

## Pięć warstw odwróconej piramidy zaufania

Zamiast polegać na ręcznym wyłapywaniu błędów na końcu procesu, odwrócona piramida przenosi ciężar na najtańsze, w pełni deterministyczne kontrole u podstawy pracy agenta:

<figure style="margin: 1.5rem 0;">
<svg viewBox="0 0 760 360" width="100%" role="img" aria-label="Odwrócona piramida zaufania: od kodu i architektury na górze do przeglądu przez człowieka na dole" xmlns="http://www.w3.org/2000/svg" style="max-width: 760px; display: block; margin: 0 auto; font-family: system-ui, -apple-system, sans-serif;">
  <rect x="0" y="0" width="760" height="360" rx="14" fill="#F4F7FA" stroke="#DCE4EE" stroke-width="1.5" />
  <text x="380" y="32" text-anchor="middle" font-size="16" font-weight="700" fill="#1A1D24">Odwrócona piramida zaufania — najszersza kontrola kosztuje najmniej</text>
  <polygon points="30,52 730,52 700,104 60,104" fill="#0066CC" />
  <text x="380" y="75" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">1. Kod i egzekwowalna architektura („kod jak ogród”)</text>
  <text x="380" y="94" text-anchor="middle" font-size="12" fill="#E3F2FD">Granice katalogów, jasne kontrakty modułów, zero wzorców „na wyczucie”</text>
  <polygon points="66,112 694,112 664,164 96,164" fill="#1C7ED6" />
  <text x="380" y="135" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">2. Typy, reguły lintera i AST (0 tokenów, milisekundy)</text>
  <text x="380" y="154" text-anchor="middle" font-size="12" fill="#E3F2FD">Zakazy importów, reguły zamiast komentarzy-wymówek, twardy sygnał w CI</text>
  <polygon points="102,172 658,172 628,224 132,224" fill="#3FA2EB" />
  <text x="380" y="195" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">3. Testy automatyczne i weryfikacja empiryczna</text>
  <text x="380" y="214" text-anchor="middle" font-size="12" fill="#F0F8FF">Testy integracyjne, property-based (Bombadil), weryfikacja uruchomienia</text>
  <polygon points="138,232 622,232 592,284 168,284" fill="#5C7CFA" />
  <text x="380" y="255" text-anchor="middle" font-size="14" font-weight="700" fill="#FFFFFF">4. Weryfikacja formalna (TLA+ / Lean 4) i prompty</text>
  <text x="380" y="274" text-anchor="middle" font-size="12" fill="#EDF2FF">Krytyczne maszyny stanów i instrukcje jako wsparcie, nie jedyna bariera</text>
  <polygon points="174,292 586,292 556,342 204,342" fill="#D91E63" />
  <text x="380" y="314" text-anchor="middle" font-size="13.5" font-weight="700" fill="#FFFFFF">5. Przegląd przez człowieka</text>
  <text x="380" y="332" text-anchor="middle" font-size="11.5" fill="#FCE4EC">Najdroższa, ostatnia linia decyzji i ryzyka — nie pierwszy filtr</text>
</svg>
<figcaption style="text-align: center; font-size: 0.875rem; color: var(--vp-c-text-2); margin-top: 0.5rem;">Hierarchia barier jakości według wystąpienia Lauren Tan (AI Engineer Code Summit 2026): im wyżej w piramidzie zatrzymasz błąd, tym mniejszy koszt tokenów i czasu zespołu.</figcaption>
</figure>

### Jak przekładać warstwy na praktykę zespołu

| Warstwa | Co blokuje | Koszt uruchomienia | Przykłady z praktyki i `pstack 0.15.51` |
|---|---|---|---|
| **1. Kod i architektura** | Złe granice odpowiedzialności i wzorce „wymagające wyczucia” | Zero w CI (wbudowane w strukturę) | Podział na katalogi o jawnych rolach, zakaz używania kruchego API w kodzie produktu (np. `useEffect` wyłącznie w warstwie frameworka), [Architektura czterech warstw](/structure/architecture) |
| **2. Typy, lint i AST** | Powtarzające się klasy błędów i komentarze-obejścia | Milisekundy, 0 tokenów | `tsc --noEmit`, reguły ESLint (`no-restricted-imports`, `no-warning-comments`), [Zamień zasady w kontrole](/quality/deterministic-gates) |
| **3. Testy i weryfikacja empiryczna** | Regresje funkcjonalne i błędy integracyjne | Sekundy–minuty w CI | Testy integracyjne, property-based testing (np. losowe dane i nietypowe znaki), [create-verification-skill](/skills/create-verification-skill) |
| **4. Weryfikacja formalna i prompty** | Błędy w krytycznych maszynach stanów oraz rozjazd intencji | Wyższy koszt modelowania i tokenów | [statechart](/skills/statechart) (TLA+ / Lean 4), sekwencja [in-your-own-words](/skills/in-your-own-words) → [sharpen](/skills/sharpen) |
| **5. Przegląd przez człowieka** | Ryzyko biznesowe, bezpieczeństwo i kierunek produktu | Najdroższy zasób zespołu | Ocena dowodów działania zamiast ręcznego szukania literówek, [Przegląd dowodów](/quality/evidence-review) |

## Trzy etapy dojrzałości pętli („popraw pętlę, zanim ją zautomatyzujesz”)

W podejściu opisanym przez Lauren Tan automatyzacja („fabryka oprogramowania”) jest dopiero trzecim etapem, a nie punktem startowym:

1. **Niskie zaufanie (człowiek sprawdza):** dopisujesz pierwszą regułę lintera, która blokuje nowe przypadki złego wzorca, i sprzątasz stare miejsca w kodzie (w opisanym przez autorkę przykładzie liczba reguł kontroli rosła stopniowo — od 7 do 167 w ciągu ok. 4 miesięcy).
2. **Wysokie zaufanie (agent sprawdza w pętli):** agent sam uruchamia kompilator, linter, testy i weryfikację empiryczną, aż cały pakiet dowodowy zaświeci się na zielono ([Weryfikacja i wdrożenie](/guide/06-verify-and-ship)).
3. **Pętla zewnętrzna (automatyzacja):** dopiero gdy pętla wewnętrzna daje powtarzalną jakość, ma sens wyzwalanie jej ze zdarzeń (np. zgłoszeń lub harmonogramu — [Automatyzacja Benny](/benny/), [Praca nocna](/guide/07-overnight)).

## Granica stosowania i rola człowieka

- **Nie zaczynaj od etapu 3.** Automatyzacja repozytorium bez typów, lintera i testów nie przyspiesza dostarczania — przyspiesza wyłącznie produkcję długu technicznego.
- **Nie wkładaj wszystkiego do promptu.** Zasada [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure) mówi jasno: druga powtórka tej samej uwagi oznacza, że reguła ma awansować z warstwy 4 (prompt) do warstwy 1 lub 2 (architektura / lint).

## Źródła pierwotne i kontekst

- **Lauren Tan, AI Engineer Code Summit 2026:** [„All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — pięć warstw piramidy zaufania, metafora ogrodu, wzrost liczby reguł kontroli (7 → 167) oraz trzy etapy pętli.
- **Lauren Tan (`@poteto`) na X:** [wątek „kod jak rwąca rzeka”](https://x.com/poteto/status/2116191971714953262) — dlaczego instrukcje tekstowe ustępują automatycznym kontrolom.
- **Kompilacja społecznościowa (nieoficjalna `poteto.fyi`):** [Loops You Can Trust](https://poteto.fyi/en/articles/loops-you-can-trust/) — skrót eseju o wąskim gardle weryfikacji w pętlach agentowych.
