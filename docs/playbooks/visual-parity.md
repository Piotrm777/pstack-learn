---
title: "Zgodność wizualna"
description: "Playbook Visual parity z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Zgodność wizualna

<span class="doc-tag">Playbook · <code>visual-parity</code></span>

<GuideBox>

**Po co jest ten playbook.** Zapewnia, że po migracji komponent wygląda identycznie co do piksela. Miarą zgodności jest automatyczne porównanie obrazów.

**Kiedy go użyć.** Gdy przenosisz istniejący interfejs do innej technologii lub ujednolicasz dwie implementacje tego samego widoku, a wygląd nie może się zmienić.

**Co daje w praktyce.** Przed jakąkolwiek zmianą agent zapisuje wzorcowe zrzuty ekranu. Potem przenosi po jednym komponencie i powtarza porównanie, aż różnica zniknie. Nie wolno mu poprawiać wzorca, żeby test przeszedł.

</GuideBox>

## Tłumaczenie

### Visual parity {#visual-parity}

**Ty odpowiadasz za równoważność co do piksela. Wersja bazowa jest specyfikacją. Nie zmieniasz jej.** Równoważność weryfikuje się przez porównanie obrazów, a nie na oko.

1. Najpierw, przed jakąkolwiek migracją, ustal wersję bazową: środowisko testów regresji wizualnej, które wykonuje zrzuty ekranu bieżącego komponentu we wszystkich jego stanach, a przy dopasowywaniu dwóch implementacji także zrzuty wersji docelowej. Bez wersji bazowej nie można twierdzić, że osiągnięto zgodność. To warunek wstępny blokujący dalszą pracę, a nie zadanie do wykonania później.
2. Zasady wykluczające skróty, które trzeba jasno podać i których trzeba przestrzegać: nie modyfikuj środowiska testowego, nie ingeruj w wersję bazową i nie zmieniaj struktury komponentu po to, by porównanie zakończyło się powodzeniem. Jeśli wersja bazowa wygląda na błędną, zatrzymaj się i zapytaj, nie edytuj jej.
3. Migruj po jednym komponencie. Prowadź pracę równolegle w osobnych worktree (osobnych katalogach roboczych Git), z jednym właścicielem dla każdego komponentu (skill zasady **separate-before-serializing-shared-state**). Współdzielone podstawowe elementy migruj najpierw, jako etap blokujący dalszą pracę.
4. Zweryfikuj każdy komponent względem jego wersji bazowej przez porównanie obrazów w odpowiednim interfejsie za pomocą skilla sterującego. Niezerowa różnica oznacza niepowodzenie. Zbadaj różnice między pikselami. Używaj `/loop` dla każdego komponentu, aż różnica wyniesie zero.
5. Uruchom **Opening a PR** dla każdego komponentu lub każdej bezpiecznej grupy zmian.

**Odpowiedź:** zmigrowane komponenty, wynik porównania dla każdego z nich, lokalizacja środowiska testowego wersji bazowej, pozostała praca.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/visual-parity.md</div>

<<< @/sources/skills/poteto-mode/playbooks/visual-parity.md {md}

</details>

Zobacz też: [Rozdzielaj współdzielony stan przed szeregowaniem](/principles/separate-before-serializing-shared-state), [Udowodnij, że działa](/principles/prove-it-works).
