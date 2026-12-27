---
title: Zatrzymaj quick-fixy i błędne założenia
description: Ścieżki jakości 1 i 2 — jak zatrzymać doraźne łatanie objawów i uzgodnić intencję przed pierwszą linią kodu, z deterministycznymi kontrolami dla pstack 0.15.51.
pstack_version: "0.15.51"
last_verified: "2026-12-27"
---

# Zatrzymaj quick-fixy i błędne założenia

<span class="doc-tag">Inżynieria jakości · Ścieżki 1 i 2 · <code>pstack 0.15.51</code></span>

<GuideBox>

**Jakie problemy rozwiązuje ta strona.** Dwa najczęstsze źródła zmarnowanej pracy agentów: (1) doraźne łatanie objawu zamiast przyczyny źródłowej oraz (2) szybkie wygenerowanie poprawnego technicznie kodu, który realizuje błędnie zrozumiane wymaganie.

**Co dostajesz.** Dwie gotowe ścieżki pracy z przykładami wadliwego diffu, konkretnymi komendami `pstack 0.15.51`, wariantem bez wtyczki oraz deterministycznymi testami i kontraktami typów (czerwony przed zmianą, zielony po niej).

**Metadane aktualności.** Zweryfikowano dla `pstack 0.15.51` · ostatnia weryfikacja: `2026-12-27`.

</GuideBox>

---

## Ścieżka 1: Agent łata objaw („quick fix”), a błąd wraca {#sciezka-1-quick-fix}

### 1. Objaw i zły diff

Użytkownicy zgłaszają, że po ponowieniu żądania webhooka zamówienie dostaje podwójną wysyłkę powiadomienia albo formularz zapisuje pustą datę. Agent, poproszony o „szybką poprawkę”, dopisuje warunek obronny na końcu łańcucha (w warstwie widoku lub wysyłki) zamiast sprawdzić, dlaczego system w ogóle wygenerował zduplikowane zdarzenie:

```diff
// ZŁY DIFF: maskuje objaw zamiast usunąć przyczynę źródłową
 export async function sendOrderEmail(order: Order) {
+  if (!order.createdAt) return // quick fix: czasem data jest pusta
+  if (recentCache.has(order.id)) return // quick fix: chroni przed duplikatem w pamięci procesu
+  recentCache.add(order.id)
   await mailer.send(order)
 }
```

Po restarcie procesu albo przy dwóch instancjach serwera błąd wraca, a niepoprawny rekord nadal trafia do bazy i raportów.

### 2. Teza w dwóch zdaniach

Doraźna łatka ukrywa niespójny stan zamiast go usunąć, przez co ten sam defekt wypływa w kolejnych miejscach systemu i utrudnia przyszłe debugowanie. W podejściu *shift left* błąd trzeba zatrzymać w pierwszym punkcie, w którym system złamał niezmiennik — zanim powstanie kod obronny w dziesięciu konsumentach.

### 3. Kroki w `pstack` (0.15.51) i wariant bez wtyczki

**W `pstack 0.15.51`:**
1. Jeśli nie znasz dobrze ścieżki danych, zacznij od [Rozumienia kodu](/guide/03-understand): użyj `/how`, aby agent prześledził przepływ od wejścia API do zapisu.
2. Uruchom zadanie w [poteto-mode](/entry/poteto-mode) tak, aby uruchomił się playbook [Naprawa błędu](/playbooks/bug-fix) i zasada [Usuwaj przyczyny problemów](/principles/fix-root-causes):

```text
/poteto-mode Po ponowieniu żądania webhooka wysyłamy drugie powiadomienie.
Najpierw odtwórz błąd testem automatycznym, wskaż pierwsze miejsce złamania niezmiennika,
dopiero potem napraw przyczynę źródłową i potwierdź wynik. Bez quick-fixów w mailerze.
```

**Wariant bez `pstack`:**
Wymuś trzyetapowy kontrakt w prompcie lub checklistcie PR: (a) minimalna reprodukcja testem, który teraz nie przechodzi, (b) jednozdaniowy opis przyczyny źródłowej ze wskazaniem pliku i linii, (c) poprawka na granicy wejścia/zapisu (np. klucz idempotencji w bazie zamiast cache w RAM) + potwierdzenie zielonego testu.

### 4. Kontrola gotowa do skopiowania

Zamiast ręcznie sprawdzać logi, dopisz test integracyjny (np. Vitest), który symuluje ponowienie tego samego zdarzenia z tym samym identyfikatorem dostawy i weryfikuje twardy niezmiennik systemu:

```ts
import { describe, expect, it } from 'vitest'
import { handleWebhook } from './webhook'

describe('webhook idempotency (root cause)', () => {
  it('processes the same deliveryId exactly once across retries', async () => {
    const payload = { deliveryId: 'evt_901', orderId: 'ord_42', createdAt: '2026-12-27T10:00:00Z' }

    const first = await handleWebhook(payload)
    const retry = await handleWebhook(payload)

    expect(first.status).toBe('processed')
    expect(retry.status).toBe('duplicate_ignored')
    expect(await countSentEmails('ord_42')).toBe(1)
  })
})
```

### 5. Dowód (czerwony przed / zielony po)

- **Czerwony przed poprawką:** `AssertionError: expected 2 to be 1` — test jednoznacznie dowodzi, że handler przyjmuje duplikat i kolejkuje drugie powiadomienie.
- **Zielony po poprawce:** unikalny indeks na `delivery_id` w tabeli zdarzeń (lub atomowy `INSERT ... ON CONFLICT DO NOTHING`) zatrzymuje duplikat u źródła; test przechodzi bez żadnego warunku obronnego w `sendOrderEmail`.

### 6. Antywzorce, koszt i rola człowieka

- **Antywzorzec:** dopisywanie `if (!x) return`, `try { ... } catch {} ` albo `setTimeout` jako „stabilizacji”. Zasada [Usuwaj przyczyny problemów](/principles/fix-root-causes) dopuszcza warunek zabezpieczający wyłącznie wtedy, gdy obsługiwany stan jest legalnym stanem domeny.
- **Granica stosowania:** gdy produkcja stoi i liczą się minuty, doraźne obejście może być świadomą decyzją operacyjną człowieka — ale wyłącznie z osobnym zgłoszeniem naprawy źródłowej i testem regresyjnym w kolejnym kroku.
- **Rola człowieka:** rozstrzygnięcie, które stany są legalne w domenie, a które powinny zakończyć się twardym błędem.

---

## Ścieżka 2: Agent napisał nie to, o co chodziło {#sciezka-2-intencja}

### 1. Objaw i zły diff

Programista pisze krótkie polecenie („dodaj obsługę rabatów procentowych dla koszyka”). Agent natychmiast edytuje 12 plików, dodaje własne zaokrąglenia i nalicza rabat przed walidacją minimalnej kwoty zamówienia. Kod kompiluje się i przechodzi testy jednostkowe napisane przez samego agenta, ale łamie reguły biznesowe:

```diff
// ZŁY DIFF: kod jest czysty technicznie, ale realizuje błędne założenie biznesowe
 export function applyDiscount(totalCents: number, percent: number) {
-  return totalCents
+  // Założenie agenta: rabat można łączyć z progiem darmowej dostawy bez ograniczeń
+  return Math.round(totalCents * (1 - percent / 100))
 }
```

### 2. Teza w dwóch zdaniach

Najdroższe błędy w pracy z agentami nie wynikają ze składni, tylko z rozjazdu między intencją autora a domysłami modelu w niejednoznacznym miejscu specyfikacji. Uzgodnienie słownika, zakresu i przypadków brzegowych przed pierwszą linią kodu (*shift left* na etapie intencji) kosztuje ułamek tokenów potrzebnych na późniejsze cofanie dużego diffu.

### 3. Kroki w `pstack` (0.15.51) i wariant bez wtyczki

**W `pstack 0.15.51`** sprawdza się sekwencja czteroskokowa przed uruchomieniem implementacji:
1. [in-your-own-words](/skills/in-your-own-words) — agent własnymi słowami odtwarza cel, ograniczenia i punkty niejasne, zanim dotknie plików.
2. [reframe](/skills/reframe) — nazywa problem precyzyjnym słownikiem domenowym i technicznym, ujawniając ukryte założenia.
3. [sharpen](/skills/sharpen) — zawęża prompt do konkretnych kryteriów akceptacji i przypadków brzegowych (głębiej, nie szerzej).
4. [poteto-mode](/entry/poteto-mode) — dopiero teraz uruchamia implementację z jasnym sposobem weryfikacji.

```text
/in-your-own-words Chcemy dodać rabaty procentowe w koszyku, ale bez schodzenia poniżej
progu minimalnego i bez łączenia z kuponem kwotowym. Wypisz niejasności przed pisaniem kodu.
```

**Wariant bez `pstack`:**
Przed wdrożeniem poproś agenta wyłącznie o: (a) definicję typów wejścia/wyjścia, (b) tabelę 4–6 przypadków brzegowych (co ma się udać, a co zwrócić błąd), (c) brak edycji kodu produkcyjnego do czasu zatwierdzenia tabeli.

### 4. Kontrola gotowa do skopiowania

Przekształć zatwierdzone założenia w twardy kontrakt typów i test zachowania ([Testuj zachowanie, nie implementację](/principles/test-behavior-not-implementation)):

```ts
import { describe, expect, it } from 'vitest'

export type DiscountPolicy =
  | { kind: 'percent'; value: number; minOrderCents: number }
  | { kind: 'fixed'; cents: number }

export type DiscountResult =
  | { ok: true; finalCents: number }
  | { ok: false; reason: 'below_minimum' | 'invalid_percent' }

describe('applyDiscount contract', () => {
  it('rejects percent discount when order is below minimum threshold', () => {
    const res = applyDiscount(4_000, { kind: 'percent', value: 15, minOrderCents: 5_000 })
    expect(res).toEqual({ ok: false, reason: 'below_minimum' })
  })

  it('rejects percent outside 1..90 range instead of clamping silently', () => {
    const res = applyDiscount(10_000, { kind: 'percent', value: 120, minOrderCents: 5_000 })
    expect(res).toEqual({ ok: false, reason: 'invalid_percent' })
  })
})
```

### 5. Dowód (czerwony przed / zielony po)

- **Czerwony przed poprawką:** kompilator TypeScript odrzuca wywołanie bez rozróżnienia wariantu (`kind: 'percent' | 'fixed'`), a test zwraca nieoczekiwaną kwotę ujemną lub po cichu naliczony rabat zamiast `{ ok: false, reason: 'below_minimum' }`.
- **Zielony po poprawce:** oba testy przechodzą, a unia dyskryminowana w TypeScript uniemożliwia wywołującemu zignorowanie przypadku odrzucenia rabatu.

### 6. Antywzorce, koszt i rola człowieka

- **Antywzorzec:** uruchamianie całej 4-etapowej sekwencji dla trywialnej zmiany typu poprawka literówki lub zmiana nazwy zmiennej lokalnej — koszt rozmowy przekroczy wtedy koszt samej zmiany.
- **Granica stosowania:** sekwencja `in-your-own-words → reframe → sharpen` opłaca się tam, gdzie zmiana dotyka logiki biznesowej, kontraktu API, uprawnień lub więcej niż jednego modułu.
- **Rola człowieka:** zatwierdzenie przypadków brzegowych i decyzji biznesowych przed uruchomieniem generowania kodu.

---

## Źródła pierwotne i kontekst

- **Lauren Tan (`@poteto`), repozytorium `pstack 0.15.51`:** [github.com/cursor/plugins/tree/main/pstack](https://github.com/cursor/plugins/tree/main/pstack) (playbook `bug-fix`, zasada `principle-fix-root-causes`, skille `in-your-own-words`, `reframe`, `sharpen`).
- **Lauren Tan, AI Engineer Code Summit 2026:** [„All Code Is Slop (Except Mine)” (YouTube)](https://www.youtube.com/watch?v=O_zcc6Xl12g) — o przesuwaniu wykrywania błędów w lewo i budowaniu zaufania na deterministycznych kontrolach.
- **Opracowanie społecznościowe (nieoficjalna kompilacja `poteto.fyi`):** [Quick fixes considered harmful](https://poteto.fyi/en/prompts/quick-fixes-considered-harmful/) — skrót wpisu `@poteto` o szkodliwości doraźnych łatek.
- **Notatki ze streamu Lauren Tan (`@0xaneri` na X):** [20 wskazówek pracy z agentami](https://x.com/0xaneri/status/2132897573266772327) — m.in. rola doprecyzowania intencji przed uruchomieniem pętli kodowania.
