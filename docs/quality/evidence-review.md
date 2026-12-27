---
title: Przegląd dowodów zamiast przeglądu kodu
description: Ścieżka jakości 4 — jak rzetelnie oceniać duże pull requesty od agentów na podstawie pakietu dowodowego, testów własnościowych i weryfikacji empirycznej w pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Przegląd dowodów zamiast przeglądu kodu

<span class="doc-tag">Inżynieria jakości · Ścieżka 4 · <code>pstack 0.15.51</code></span>

<GuideBox>

**Jaki problem rozwiązuje ta strona.** Duże pull requesty wygenerowane przez agenta (500–2000 linii zmian) przekraczają możliwości skupienia recenzenta i kończą się pozornym zatwierdzeniem („LGTM”), przez co regresje trafiają na produkcję.

**Co dostajesz.** Konkretny szablon pakietu dowodowego dla PR, sposób użycia [create-verification-skill](/skills/create-verification-skill) i słowa kluczowego `empirical(ly)` z `pstack 0.15.51`, skrypt sprawdzający kompletność dowodów w CI oraz jasne granice, kiedy nadal trzeba przeczytać kod linia po linii.

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

---

## Ścieżka 4: PR jest za duży na rzetelny review („LGTM”) {#sciezka-4-przeglad-dowodow}

### 1. Objaw i zły opis PR

Agent otwiera pull request z 28 zmienionymi plikami i opisem złożonym z samych deklaracji, których nie da się zweryfikować jednym rzutem oka:

```markdown
## Podsumowanie (ZŁY OPIS PR — same deklaracje bez dowodów)
- Przebudowano moduł rozliczeń i obsługę ponowień.
- Dodano walidację formularza i obsługę błędów.
- Wszystko wygląda poprawnie i powinno działać.
```

Recenzent przewija kilkanaście ekranów diffu, nie ma czasu odtwarzać 6 scenariuszy ręcznie i klika „Approve”. Po wdrożeniu okazuje się, że ścieżka błędu sieciowego zwraca pusty ekran, bo agent sprawdził wyłącznie szczęśliwą ścieżkę w mocku.

### 2. Teza w dwóch zdaniach

Gdy pisanie kodu tanieje o rząd wielkości, wąskim gardłem przestaje być generowanie linii, a staje się nim weryfikacja (teza z *Verification Is the Bottleneck* oraz *Loops You Can Trust*). Zamiast wymagać od człowieka czytania każdej linii wygenerowanego kodu, wymagaj od agenta twardego **pakietu dowodowego** z uruchomienia prawdziwej aplikacji, testów własnościowych (property-based) i bramek CI.

### 3. Kroki w `pstack` (0.15.51) i wariant bez wtyczki

**W `pstack 0.15.51`:**
1. Zbuduj dedykowany skill weryfikacyjny dla projektu za pomocą [create-verification-skill](/skills/create-verification-skill) (i utrzymuj go przez [maintain-verification-skill](/skills/maintain-verification-skill)), aby agent testował aplikację tak jak prawdziwy użytkownik, a nie przez wybiórcze mocki.
2. Stosuj zasady rozdziału [Weryfikacja i wdrożenie](/guide/06-verify-and-ship) oraz [Udowodnij, że działa](/principles/prove-it-works).
3. W prompcie wymuszaj twardy dowód słowem kluczowym **`empirical(ly)`** (np. „prove empirically against the running server”), które kieruje agenta do uruchomienia komend i zacytowania rzeczywistego wyjścia zamiast zgadywania:

```text
/poteto-mode Przebuduj obsługę ponowień płatności.
Verify empirically: uruchom typecheck, lint, test integracyjny z prawdziwą bazą
oraz test property-based dla losowych kwot i ponowień. W opisie PR wklej
rzeczywiste wyniki komend i artefakty dowodowe.
```

**Wariant bez `pstack`:**
Dodaj do szablonu `.github/pull_request_template.md` obowiązkową sekcję „Pakiet dowodowy” (komenda, kod wyjścia, zrzut lub log z uruchomienia, przypadek brzegowy) i zablokuj merge w CI, jeśli nie przeszły testy integracyjne i check kompletności opisu.

### 4. Kontrola gotowa do skopiowania

Dwa elementy do wklejenia do repozytorium: (a) przykład testu własnościowego (property-based), który wykrywa przypadki brzegowe pominięte w zwykłych testach jednostkowych, oraz (b) lekki check CI wymagający sekcji dowodowej w PR:

```ts
// tests/retry-policy.prop.test.ts — test własnościowy (bez ręcznego wymyślania każdego przypadku)
import { describe, expect, it } from 'vitest'
import fc from 'fast-check'
import { computeBackoffMs } from '../src/retry'

describe('computeBackoffMs invariants', () => {
  it('stays bounded and monotonic across arbitrary retry attempts and jitter', () => {
    fc.assert(
      fc.property(
        fc.integer({ min: 0, max: 50 }),
        fc.double({ min: 0, max: 1, noNaN: true }),
        (attempt, jitter) => {
          const ms = computeBackoffMs(attempt, jitter)
          expect(Number.isFinite(ms)).toBe(true)
          expect(ms).toBeGreaterThanOrEqual(100)
          expect(ms).toBeLessThanOrEqual(30_000)
        }
      )
    )
  })
})
```

```bash
# scripts/check-pr-evidence.sh — twarda bramka w CI dla opisu PR
set -euo pipefail
PR_BODY="${PR_BODY:-}"
for section in "## Dowód uruchomienia" "## Bramki CI" "## Przypadki brzegowe"; do
  if ! printf '%s' "$PR_BODY" | grep -Fq "$section"; then
    echo "BŁĄD: brak wymaganej sekcji w opisie PR: $section" >&2
    exit 1
  fi
done
echo "OK: pakiet dowodowy obecny w opisie PR."
```

### 5. Dowód (czerwony przed / zielony po)

- **Czerwony przed poprawką:** `check-pr-evidence.sh` kończy się kodem `1` dla PR z opisem „powinno działać”, a test własnościowy natychmiast znajduje kontrprzykład (np. `attempt = 40` daje `Infinity` lub przekracza limit `30_000 ms`).
- **Zielony po poprawce:** funkcja `computeBackoffMs` ma jawne ograniczenie górne przed mnożeniem, test własnościowy przechodzi na 100 losowych próbach, a recenzent ocenia 3 konkretne artefakty dowodowe zamiast zgadywać z 1000 linii diffu.

### 6. Antywzorce, koszt i rola człowieka

- **Antywzorzec:** „teatr dowodów” — wklejanie zrzutu ekranu z zielonego mocka, który w ogóle nie uruchamia prawdziwej ścieżki danych, albo zastępowanie testu integracyjnego deklaracją agenta „uruchomiłem i działa”.
- **Granica stosowania (kiedy nadal czytasz kod linia po linii):** autoryzacja i uprawnienia, kryptografia, migracje destrukcyjne bazy danych, publiczne kontrakty API oraz płatności. W tych obszarach pakiet dowodowy **uzupełnia**, a nie zastępuje szczegółowego przeglądu kodu przez człowieka.
- **Rola człowieka:** weryfikacja, czy przedstawiony dowód rzeczywiście testuje właściwy niezmiennik biznesowy (a nie tautologię napisaną pod konkretny diff).

---

## Źródła pierwotne i kontekst

- **Lauren Tan, AI Engineer Code Summit 2026:** [„All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — weryfikacja w uruchomieniu, mapy funkcji i testy własnościowe UI (Bombadil).
- **Lauren Tan (`@poteto`) na X:** [„empirical(ly)” w promptach](https://x.com/poteto/status/2127183911050690606) — jak wymuszać na agencie weryfikację empiryczną zamiast przypuszczeń.
- **Anthropic Engineering:** [How the Claude Code team thinks about verification](https://claude.dev/blog/how-the-claude-code-team-thinks-about-verification/) oraz [Solving code review at Anthropic](https://claude.dev/blog/solving-code-review-at-anthropic/).
- **Ross Richardson (`@rossjrichardson` na X):** [Verification Is the Bottleneck](https://x.com/rossjrichardson/status/2130671422452510888) — omówienie roli weryfikacji w pracy z `pstack`.
