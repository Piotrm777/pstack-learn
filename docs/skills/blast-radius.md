---
title: "blast-radius"
description: "Skill narzędziowy blast-radius z pstack 0.15.51 — omówienie, pełne tłumaczenie i angielski oryginał."
---

# blast-radius

<span class="doc-tag">Skill narzędziowy · <code>blast-radius</code></span>

<GuideBox>

**Po co jest ten skill.** Ustala zasięg skutków zmiany poza samym diffem i dowodzi, że zmiana jest bezpieczna, uruchamiając rzeczywisty kod.

**Kiedy go użyć.** Przed dostarczeniem zmiany, gdy pytasz, co może ona zepsuć, lub gdy przeglądasz mały diff, do którego nie masz jeszcze zaufania.

**Co daje w praktyce.** Otrzymujesz wskazanie faktu, od którego zależy bezpieczeństwo zmiany, dowód z uruchomienia kodu oraz osobne listy potwierdzonych i wykluczonych zagrożeń.

</GuideBox>

## Tłumaczenie

**Opis:** Zanim zmiana zostanie dostarczona, ustal, co może zepsuć w innych miejscach, poza samym diffem, i udowodnij ten jeden fakt, dzięki któremu jest bezpieczna, uruchamiając rzeczywisty kod zamiast opisywać to słowami. Używaj dla pytań „jaki jest zasięg skutków X”, „co to może zepsuć” lub przy przeglądzie małego diffa, do którego nie masz zaufania.

Ustal, co zmiana psuje w innych miejscach, zanim zostanie dostarczona. Używaj dla pytań „jaki jest zasięg skutków X”, „co to może zepsuć” lub przy przeglądzie małego diffa, do którego jeszcze nie masz zaufania.

Uzupełnia skille `how` i `why`. `how` mówi, co robi kod. `why` mówi, dlaczego ma taką postać. Zasięg skutków mówi, co zmiana psuje w innych miejscach.

Wypisanie miejsc wywołujących nie jest celem. Agent może je znaleźć przez grep w sekundę. Celem są uszkodzenia, których grep nie pokaże.

### Nie ufaj własnemu opisowi {#dont-trust-your-own-writeup}

Opis zasięgu skutków, który brzmi przekonująco, jest bezwartościowy. Czyta się go przekonująco niezależnie od tego, czy jest prawdziwy. Dlatego nie przekazuj samego opisu. Znajdź jeden lub dwa fakty, od których wszystko zależy, i udowodnij je, uruchamiając kod.

#### Jak duża jest pewność {#how-sure-are-you}

Dla każdego faktu, od którego zależy bezpieczeństwo zmiany, przejdź tak daleko w dół tej listy, jak można to zrobić tanio, i podaj, na którym poziomie się zatrzymano.

1. Tak powiedziano. Samo w sobie bezwartościowe.
2. Wskazano wiersz kodu. Rzeczywiste `file:line` albo kod źródłowy samej biblioteki.
3. Pokazano, że niekorzystny przypadek nie może wystąpić. Prześledzono przebieg awarii krok po kroku i nie dochodzi ona do skutku.
4. Uruchomiono kod. Skrypt lub test, który wywołuje rzeczywisty kod i wyraźnie kończy się niepowodzeniem, jeśli się mylisz.
5. Odtworzono to w działającej aplikacji.

Poziom 4 to zwykle jeden mały skrypt, który importuje tę samą bibliotekę, z którą dostarczana jest aplikacja, i wywołuje dokładnie tę funkcję, która budzi obawy.

### Kroki {#steps}

1. Przeczytaj zmianę: diff, symbole, które dodaje, zmienia i usuwa, oraz to, co teraz działa inaczej, w tym część, której diff nie wyraża wprost. Pobierz PR i jego commity.
2. Znajdź ten jeden fakt, dzięki któremu zmiana jest bezpieczna. Większość zmian, które wyglądają na ryzykowne, jest bezpieczna dzięki jednemu faktowi, na przykład „to wywołanie usuwa tylko nieaktualne już wpisy pamięci podręcznej i nie robi nic więcej”. Znajdź ten fakt. Jeśli jest prawdziwy, większość ryzykownych przypadków zostaje wykluczona od razu. Poświęć czas na to, a nie na długą listę przypuszczeń.
3. Szukaj tam, gdzie kończą się możliwości grepa. Przeczytaj kod źródłowy wywoływanej biblioteki i sprawdź jej przypiętą wersję oraz wszelkie lokalne poprawki. Ustal, kiedy poszczególne rzeczy się wykonują: mikrozadania, odmontowywanie i zwalnianie zasobów, Solid a React. Prześledź to, co pomija wyszukiwanie symboli: JSON zwracany przez API, kolumnę bazy danych, format przesyłania danych, inny język odczytujący te same bajty, flagę funkcji, kod oddalony o trzy wywołania dalej.
4. Uczciwie oceń każde ryzyko. Przypisz mu rzeczywiste prawdopodobieństwo wystąpienia i rzeczywisty koszt, jeśli wystąpi. Zachowaj ryzyka, które potwierdzono. Te, które sprawdzono i wykluczono, wymień osobno. Podawaj rzeczywiste `file:line`; wyszukiwanie, które nic nie znajduje, nadal jest odpowiedzią. Nigdy nie wymyślaj miejsca wywołującego ani API.
5. Udowodnij ten jeden fakt. Napisz skrypt lub test uruchamiający rzeczywisty kod, uruchom go i wklej to, co się wydarzyło.
6. W przypadku dużej lub szerokiej zmiany przeprowadź analizę jako `arena`. Zadaj to samo pytanie więcej niż jednemu modelowi i połącz odpowiedzi. Różne modele wychwytują różne rzeczywiste błędy.

### Co przekazać {#what-to-hand-back}

- **Co robi zmiana.** Co się zmieniło, w tym część, która nie jest oczywista.
- **Jeden fakt, dzięki któremu jest bezpieczna.** Sformułuj go, podaj, do którego poziomu udało się dojść, i pokaż dowód. Jeśli nie udało się go udowodnić, napisz, że jest nieudowodniony.
- **Ryzyka.** Dla każdego wskaż sposób wystąpienia awarii, `file:line`, prawdopodobieństwo i dotkliwość oraz sposób sprawdzenia. Dla istotnych ryzyk wklej dowód.
- **Wykluczone.** Co sprawdzono i dlaczego nie stanowi problemu.
- **Przed scaleniem.** Najtańszy test lub sposób odtworzenia błędu, który wykrywa rzeczywisty błąd, w tym napisany skrypt.

Przepuść tekst przez `unslop`, powołuj się na rzeczywisty kod i usuń wszystko, co prywatne, zanim tekst trafi gdziekolwiek publicznie.

**Odpowiedź:** powyższy opis, w którym jedyny fakt zapewniający bezpieczeństwo jest albo udowodniony, albo oznaczony jako nieudowodniony.

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">skills/blast-radius/SKILL.md</div>

<<< @/sources/skills/blast-radius/SKILL.md {md}

</details>
