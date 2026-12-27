---
title: "Refaktoryzacja"
description: "Playbook Refactoring z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# Refaktoryzacja

<span class="doc-tag">Playbook · <code>refactoring</code></span>

<GuideBox>

**Po co jest ten playbook.** Zmienia strukturę kodu bez zmiany jego zachowania. Celem jest kod, który łatwiej czytać i rozumieć.

**Kiedy go użyć.** Gdy chcesz uporządkować jeden obszar systemu, a zakres zmiany jest niewielki lub średni. Duże prace obejmujące wiele części systemu trafiają do skilla `figure-it-out`.

**Co daje w praktyce.** Przed przeniesieniem czegokolwiek agent zapisuje obecne zachowanie w testach. Następnie usuwa zbędny kod, wprowadza nową strukturę małymi krokami i wycofuje zmianę, jeśli nie ułatwia ona czytania kodu.


**Dlaczego i jaki jest koszt.** Jak połączyć porządkowanie kodu z regułami architektury egzekwowanymi przez CI pokazuje [Odwrócona piramida zaufania](/quality/trust-pyramid).

</GuideBox>

## Tłumaczenie

### Refactoring {#refactoring}

**Ty odpowiadasz za kontrakt. Struktura się zmienia. Zachowanie nie.** Ten playbook różni się od Feature, który dodaje zachowanie, i od Bug fix, który je poprawia.

Jeśli porządkowanie ujawni brakującą funkcję lub rzeczywisty błąd, wydziel to i najpierw dostarcz zmianę strukturalną, zachowując utrwalony kontrakt. Przeprojektowanie jest dozwolone, ale nazwij je i skieruj do playbooka Feature. Duże lub przekrojowe prace strukturalne należą do skilla **figure-it-out**. Ten playbook dotyczy zmian od wąsko zakrojonych do średnich.

1. Najpierw utrwal kontrakt zachowania. Prześledź podsystem, którego dotyczy zmiana, aby poznać kontrakt, a następnie, zanim zmienisz strukturę, napisz test charakteryzujący, test migawkowy lub środowisko sprawdzające równoważność, które utrwali obecne zachowanie. Jeśli dany obszar nie ma pokrycia testami, napisz takie zabezpieczenie przed ingerencją w strukturę. Sprawdzanie typów i linting nie utrwalają kontraktu.
2. Nazwij strukturę, której brakuje w kodzie, zgodnie z **principle-model-the-domain**. Prosty, nieciekawy kod pozostaje bez zmian, gdy jego struktura jest już jasna i lokalna. Zmiana struktury musi usuwać rozgałęzienia lub niedozwolone stany, a nie dodawać pośrednie warstwy.
3. Nazwij docelową strukturę. Określ, jaki układ modułów, jakie typy i jaki graf wywołań powstałyby, gdyby budować ten kod dzisiaj (**principle-foundational-thinking**, **principle-redesign-from-first-principles**). Jeśli docelowa struktura przekracza granicę funkcji, przed przeniesieniem użyj skilla **architect**, aby ją określić.
4. Usuń, zanim dodasz. Usuń martwy kod, zlikwiduj opakowania mające tylko jedno wywołanie, odrzuć nadmiarowe walidatory i usuń osierocone odwołania przed wprowadzeniem nowej struktury (**principle-subtract-before-you-add**). Dostarcz najmniejszą zmianę, która prowadzi do docelowej struktury (**principle-laziness-protocol**). Spekulacyjne porządki, które „mogą pomóc”, są wycofywane.
5. Postępuj małymi krokami zachowującymi zachowanie, tak aby po każdym z nich testy utrwalające kontrakt nadal przechodziły. Przy zmianie API przenieś wszystkie wywołania i usuń stare API w tej samej serii zmian (**principle-migrate-callers-then-delete-legacy-apis**). Bez warstw zapewniających zgodność, bez równoległych starych i nowych ścieżek. Sprawdź wyrywkowo każdą zmianę nazwy w rzeczywistych plikach. Zmiany nazw niepostrzeżenie pomijają użycia w ciągach tekstowych, opisach i odwołaniach zwrotnych. Deleguj mechaniczne edycje subagentowi, używając skonfigurowanego modelu do refaktoryzacji (domyślnie `claude-opus-5-5-xhigh-fast`), i określ dokładny zakres (ścieżki plików, przenoszone nazwy, zachowanie, które ma pozostać niezmienione). Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents.
6. Udowodnij, że zachowanie się nie zmieniło, na rzeczywistym artefakcie, a nie stwierdzeniem „kod się kompiluje” (**principle-prove-it-works**). Przy większych zmianach struktury przeprowadź kontrolę równoważności: skrypt porównujący wyniki starego i nowego kodu, odtworzenie zarejestrowanych danych bazowych na nowym kodzie albo test dymny w odpowiednim interfejsie za pomocą właściwego skilla sterującego.
7. Potwierdź, że zmianę warto zachować. Miarą sukcesu jest zmniejszenie wysiłku czytelnika (**principle-minimize-reader-load**). Jeśli diff nigdzie nie zmniejsza wysiłku czytelnika, wycofaj go.
8. Uporządkuj historię przez rebase w małe, ułożone w kolejności commity. Najpierw commit usuwający zbędne elementy, potem zmiana struktury, a następnie ewentualne końcowe porządki. Ułóż je za pomocą skilla zasady **sequence-verifiable-units**, tak aby każda część zachowująca zachowanie przechodziła kontrole przed rozpoczęciem następnej. Uruchom **Opening a PR**.

**Odpowiedź:** struktura, która się zmieniła, sposób utrwalenia kontraktu użyty do jej sprawdzenia, dowód równoważności, zmiana wysiłku czytelnika, co dostarczono, a co wycofano. Bez nowego zachowania.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/poteto-mode/playbooks/refactoring.md</div>

<<< @/sources/skills/poteto-mode/playbooks/refactoring.md {md}

</details>

Zobacz też: [Usuń, zanim dodasz](/principles/subtract-before-you-add), [Zmniejsz wysiłek czytelnika](/principles/minimize-reader-load), [Przenieś wywołania i usuń stare API](/principles/migrate-callers-then-delete-legacy-apis).
