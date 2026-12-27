---
title: "Testuj zachowanie, nie implementację"
description: "Zasada Test Behavior, Not Implementation z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Testuj zachowanie, nie implementację

<span class="doc-tag">Zasada · <code>principle-test-behavior-not-implementation</code></span>

<GuideBox>

**Po co jest ta zasada.** Pomaga pisać testy, które wykrywają rzeczywiste błędy i nie psują się przy zwykłym porządkowaniu kodu.

**Kiedy jej użyć.** Za każdym razem, gdy powstaje nowy test albo trzeba zdecydować, czy zmienić lub zachować istniejący.

**Co daje w praktyce.** Test obliczania rabatu sprawdza końcową kwotę dla konkretnego koszyka. Nie sprawdza, ile razy funkcja wywołała prywatną metodę pomocniczą.

</GuideBox>

## Tłumaczenie

### Opis {#description}

Stosuj podczas pisania, zmieniania lub zachowywania testu. Sprawdzaj to, co mogą zaobserwować użytkownicy kodu, aby test kończył się niepowodzeniem, gdy to zachowanie przestaje działać, i nadal przechodził, gdy zmienia się tylko wnętrze kodu.

### Test Behavior, Not Implementation — testuj zachowanie, nie implementację {#test-behavior-not-implementation}

Test jest twierdzeniem o tym, co użytkownicy kodu mogą zaobserwować przez jego interfejs: zwracane wartości, błędy, stan, który mogą odczytać, oraz skutki w systemach zewnętrznych. Prywatne funkcje pomocnicze, wewnętrzna kolejność wywołań i dane pośrednie są implementacją.

Oceń każdy test względem dwóch wyobrażonych zmian:

- **Zepsuj zachowanie** (błędna wartość, pominięty lub podwojony skutek). Jeśli test nadal przechodzi, niczego nie dowodzi. Typowe przyczyny to zbyt mało precyzyjna asercja, wartość oczekiwana obliczana przez testowany kod oraz asercja dotycząca danych, które sam test utworzył.
- **Zmień wnętrze kodu**, zachowując każdy obserwowalny wynik. Jeśli test zakończy się niepowodzeniem, jest przywiązany do implementacji.

Zachowaj test, który wykrywa pierwszą zmianę i przechodzi po drugiej. Pozostałe przepisz lub usuń. Uruchamiaj kod przez jego publiczny interfejs z konkretnymi danymi wejściowymi, a wartość oczekiwaną wyprowadź z wymagania. To, co otrzymuje usługa zewnętrzna, jest zachowaniem. Wywołanie wewnętrznej funkcji pomocniczej nim nie jest. Do testu „to nigdy się nie zdarza” dodaj przypadek, w którym to się zdarza. Sprawdzaj typ błędu, na podstawie którego kod wywołujący wybiera dalsze działanie, a nie komunikat.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/principle-test-behavior-not-implementation/SKILL.md</div>

<<< @/sources/skills/principle-test-behavior-not-implementation/SKILL.md {md}

</details>

Zobacz też: [Udowodnij, że działa](/principles/prove-it-works), [Refaktoryzacja](/playbooks/refactoring).
