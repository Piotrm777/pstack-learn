---
title: Zamień zasady w kontrole
description: Ścieżki jakości 3 i 5 — jak wyeliminować rozwlekły slop, komentarze-wymówki i powtarzające się uwagi z review za pomocą reguł lintera, typów i testów w CI.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Zamień zasady w kontrole

<span class="doc-tag">Inżynieria jakości · Ścieżki 3 i 5 · <code>pstack 0.15.51</code></span>

<GuideBox>

**Jakie problemy rozwiązuje ta strona.** Dwie bolączki zespołów intensywnie korzystających z agentów: (1) kod, który przechodzi testy, ale tonie w nadmiarowych komentarzach i niepotrzebnych warstwach („slop”), oraz (2) powracające na code review te same uwagi, na które zespół marnuje czas i tokeny.

**Co dostajesz.** Konkretne reguły ESLint / TypeScript gotowe do wklejenia do CI, sposób użycia [no-comments](/skills/no-comments), [correct](/skills/correct) i [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure) oraz jasne granice kosztu weryfikacji LLM.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

---

## Ścieżka 3: Kod działa, ale to rozwlekły slop i komentarze-wymówki {#sciezka-3-slop-i-komentarze}

### 1. Objaw i zły diff

Agent dostarcza działającą funkcję, ale wypełnia ją komentarzami opisującymi oczywistości albo usprawiedliwiającymi kruche obejścia. Podczas kolejnej edycji kod się zmienia, komentarz zostaje i wprowadza w błąd kolejnych ludzi i agentów:

```diff
// ZŁY DIFF: komentarz-wymówka zastępuje prawdziwe wymuszenie ograniczenia
 export function syncBillingStatus(invoice: Invoice) {
+  // WAŻNE: zawsze najpierw wywołaj normalizeCurrency, bo inaczej format kwoty się rozjedzie!
+  // Ustawiamy status na paid
+  invoice.status = 'paid'
+  // Obejście: nie usuwaj tej linii bez sprawdzenia modułu eksportu
+  return saveInvoice(invoice)
 }
```

### 2. Teza w dwóch zdaniach

W szybko płynącym repozytorium („kod jak rwąca rzeka”) reguły zapisane wyłącznie w prompcie lub `AGENTS.md` przegrywają ze statystyką modelu i wyparowują przy kolejnych sesjach. Komentarz ostrzegający przed złym użyciem funkcji to zwykle ukryte wymaganie, które powinno być typem, regułą lintera albo testem w CI.

### 3. Kroki w `pstack` (0.15.51) i wariant bez wtyczki

**W `pstack 0.15.51`:**
1. Po zakończeniu implementacji uruchom [no-comments](/skills/no-comments) — wywołuje subagenta Comment Sicko, który klasyfikuje komentarze na szum, wymówki i ukryte ograniczenia.
2. Zastosuj zasadę [Minimalizuj obciążenie czytelnika](/principles/minimize-reader-load): usuń zbędne warstwy pośrednie, a ograniczenie z komentarza (np. wymóg znormalizowanej waluty) zakoduj w typie (`NormalizedInvoice`) lub regule lintera.

```text
/no-comments Przejrzyj zmienione pliki w tym branchu. Usuń komentarze powtarzające kod,
a każde ograniczenie opisane w komentarzu zamień na typ TypeScript albo regułę ESLint.
```

**Wariant bez `pstack`:**
Dodaj do konfiguracji ESLint w CI twardą regułę blokującą komentarze-wymówki i wyciszanie lintera bez jawnego powodu, oraz sprawdź diff przed merge lokalnym `npm run lint`.

### 4. Kontrola gotowa do skopiowania

Konfiguracja ESLint (flat config `eslint.config.js`), która odrzuca komentarze obchodzące reguły i nieuzasadnione dyrektywy `eslint-disable`, zachowując jawną listę dozwolonych wyjątków (np. dyrektywy kompilatora lub adnotacje licencyjne):

```js
// eslint.config.js — twarda bramka jakości w CI
export default [
  {
    rules: {
      'no-warning-comments': [
        'error',
        { terms: ['quick fix', 'hack', 'nie usuwaj', 'do not remove'], location: 'anywhere' }
      ],
      'no-restricted-syntax': [
        'error',
        {
          selector: "CallExpression[callee.property.name='toUpperCase'][callee.object.name='currency']",
          message: 'Użyj typu NormalizedCurrency z modułu money zamiast ręcznego toUpperCase().'
        }
      ]
    },
    linterOptions: {
      reportUnusedDisableDirectives: 'error'
    }
  }
]
```

### 5. Dowód (czerwony przed / zielony po)

- **Czerwony przed poprawką:** `eslint src/billing.ts` kończy się kodem wyjścia `1` z błędem `Unexpected 'nie usuwaj' comment (no-warning-comments)` — pull request zostaje automatycznie zatrzymany w CI.
- **Zielony po poprawce:** funkcja przyjmuje typ `NormalizedInvoice` (kompilator wymusza wcześniejszą normalizację), komentarz-wymówka znika, a `eslint` i `tsc --noEmit` kończą się kodem `0`.

### 6. Antywzorce, koszt i rola człowieka

- **Antywzorzec:** bezmyślny zakaz absolutnie wszystkich komentarzy (np. wycinanie linków do RFC, opisów nietypowego algorytmu z dowodem matematycznym albo uzasadnień kompatybilności wstecznej).
- **Granica stosowania:** dobry komentarz wyjaśnia *dlaczego* istnieje zewnętrzne ograniczenie, którego nie da się wyrazić w typach (np. błąd w zewnętrznym API); zły komentarz tłumaczy *co* robi kod lub prosi, żeby „pamiętać o kolejności wywołań”.
- **Rola człowieka:** utrzymanie wąskiej, jawnej listy dozwolonych wyjątków w konfiguracji lintera.

---

## Ścieżka 5: Ten sam błąd wraca i przepalamy tokeny na review {#sciezka-5-powtarzajace-sie-bledy}

### 1. Objaw i zły diff

Zespół po raz trzeci w tym tygodniu zwraca agentowi tę samą uwagę na review (np. „nie importuj warstwy bazy bezpośrednio z komponentu UI” albo „każdy endpoint musi mieć schemat walidacji wejścia”). Zamiast zablokować klasę błędu lokalnie, zespół dopisuje kolejne zdania do promptu i odpala kosztowne wielomodelowe review na każdym PR:

```diff
// ZŁY DIFF: warstwa prezentacji sięga bezpośrednio do klienta bazy danych
+import { db } from '../../infra/db'
 export function InvoiceSummaryCard({ id }: { id: string }) {
+  const row = db.query('SELECT * FROM invoices WHERE id = $1', [id])
   return renderCard(row)
 }
```

### 2. Teza w dwóch zdaniach

Jeśli tę samą instrukcję trzeba powtórzyć drugi raz, miejsce tej reguły nie jest w tekście promptu, tylko w strukturze repozytorium (reguła lintera, granica importów, test architektoniczny lub typ). Deterministyczna kontrola kosztuje ułamek sekundy i zero tokenów przy każdym kolejnym uruchomieniu — w przeciwieństwie do powtarzania recenzji przez LLM.

W wystąpieniu Lauren Tan na AI Engineer Code Summit 2026 zespół pracujący na `pstack` raportował skalę **11 000 pull requestów w jeden miesiąc (październik 2026) przy ok. 0,5% cofnęć (revert rate)** — przy zastrzeżeniu, że dotyczy to jednego zespołu produktowego dysponującego już silną architekturą, zestawem reguł linta i automatyczną weryfikacją (liczby tej nie należy traktować jako gwarancji dla kodu pozbawionego testów i granic modułów).

### 3. Kroki w `pstack` (0.15.51) i wariant bez wtyczki

**W `pstack 0.15.51`:**
1. Zastosuj zasadę [Zapisuj wnioski w strukturze](/principles/encode-lessons-in-structure): po drugim wystąpieniu tego samego błędu przestań poprawiać prompt.
2. Uruchom skill [correct](/skills/correct) — analizuje powtarzające się pomyłki agentów w repozytorium i przekłada każdą na konkretne wymuszenie (lint, typ, skrypt, test).
3. Skilla [interrogate](/skills/interrogate) (wielomodelowe review adwersarialne) używaj oszczędnie — tylko dla zmian wysokiego ryzyka (bezpieczeństwo, migracje, krytyczne kontrakty), a nie zamiast brakującego lintera.

```text
/correct Agenci trzeci raz zaimportowali moduł infra/db bezpośrednio w katalogu ui/.
Zaproponuj i dodaj deterministyczną regułę (ESLint no-restricted-imports lub test),
która zablokuje taki import lokalnie i w CI.
```

**Wariant bez `pstack`:**
Przy każdym drugim powtórzeniu tej samej uwagi na PR wprowadź zasadę zespołu: autor lub recenzent dopisuje regułę `no-restricted-imports` / test architektoniczny w tym samym PR albo w osobnym zadaniu jeszcze przed kolejnym sprintem.

### 4. Kontrola gotowa do skopiowania

Reguła ESLint blokująca bezpośrednie importy z warstwy infrastruktury w warstwie UI (działa lokalnie, w IDE agenta i w CI bez użycia ani jednego tokena LLM):

```js
// eslint.config.js — egzekwowanie granic architektury
export default [
  {
    files: ['src/ui/**/*.{ts,tsx}'],
    rules: {
      'no-restricted-imports': [
        'error',
        {
          patterns: [
            {
              group: ['**/infra/db*', '../infra/*', '../../infra/*'],
              message: 'Warstwa UI nie może importować bezpośrednio infra/db. Użyj serwisu domenowego z src/services/.'
            }
          ]
        }
      ]
    }
  }
]
```

### 5. Dowód (czerwony przed / zielony po)

- **Czerwony przed poprawką:** `eslint src/ui/InvoiceSummaryCard.tsx` zwraca błąd `'../../infra/db' import is restricted from being used by a pattern` z jasną instrukcją naprawczą — agent dostaje natychmiastowy komunikat zwrotny i poprawia import w pierwszej iteracji.
- **Zielony po poprawce:** komponent pobiera dane przez `src/services/invoices.ts`, reguła przechodzi z kodem wyjścia `0`, a klasa błędu znika z przyszłych review.

### 6. Antywzorce, koszt i rola człowieka

- **Antywzorzec:** zastępowanie brakującego lintera wielokrotnym uruchamianiem recenzji LLM (`/interrogate` lub kilku agentów sprawdzających ten sam styl) — podnosi koszt tokenów, wydłuża czas i nadal nie daje 100% powtarzalności.
- **Granica stosowania:** nie każdą regułę warto zamieniać w lint po pierwszym jednorazowym potknięciu — reguła „drugiego wystąpienia” chroni przed przeinżynierowaniem konfiguracji.
- **Rola człowieka:** przegląd nowych reguł CI, aby błędy lintera niosły jasny komunikat „co zrobić zamiast tego” (dobry komunikat naprowadza zarówno programistę, jak i agenta).

---

## Źródła pierwotne i kontekst

- **Lauren Tan, AI Engineer Code Summit 2026:** [„All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — hierarchia zaufania, zastępowanie komentarzy regułami lintera, architektura egzekwowana narzędziami oraz skala 11 000 PR / ~0,5% revert rate.
- **Lauren Tan (`@poteto`) na X:** [wątek „kod jak rwąca rzeka”](https://x.com/poteto/status/2116191971714953262) — dlaczego zasady dla agentów muszą być zakodowane w automatycznych kontrolach, a nie w prozie.
- **Lauren Tan (`@poteto`), repozytorium `pstack 0.15.51`:** [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack) (skille `no-comments`, `correct`, `interrogate` oraz zasady `principle-encode-lessons-in-structure`, `principle-minimize-reader-load`).
- **Opracowanie społecznościowe (nieoficjalna kompilacja `poteto.fyi`):** [Ban comments and weed them out with /no-comments](https://poteto.fyi/en/prompts/ban-comments-and-weed-them-out-with-no-comments/) — kontekst powstania skilla `/no-comments`.
