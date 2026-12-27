@@pl-guide
**Po co jest ten playbook.** Pozwala szybko i tanio rozstrzygnąć decyzję projektową na jednorazowym prototypie. Kod prototypu nie jest przeznaczony do wdrożenia.

**Kiedy go użyć.** Gdy nie wiadomo, który układ ekranu, sposób interakcji lub wariant działania będzie najlepszy, a odpowiedź można uzyskać, uruchamiając prosty przykład.

**Co daje w praktyce.** Agent buduje kilka wariantów w odizolowanym katalogu i umieszcza je pod jednym przełącznikiem. Pokazuje je użytkownikowi wraz z rekomendacją, a właściwą implementację przekazuje do playbooka nowej funkcji.

@@en-guide
**Purpose.** Resolves a design decision quickly and cheaply with a throwaway prototype. The prototype code is not meant to ship.

**When to use it.** When it is unclear which screen layout, interaction, or behavior is best, and a simple running example can answer the question.

**What it gives you.** The agent builds several variants in an isolated directory and puts them behind a single switcher. It presents them with a recommendation and hands the actual implementation to the Feature playbook.

@@pl
### Prototype

**Ty odpowiadasz za decyzję projektową, a nie za kod. Prototyp jest narzędziem jednorazowym. Właściwa implementacja przebiega zgodnie z playbookiem Feature.**

To jedyny playbook, w którym odwracają się reguła „najmniejszej zmiany” z Laziness Protocol i wymagania dotyczące weryfikacji. Szybkość jest ważniejsza niż dopracowanie, jakość kodu nie ma znaczenia, nie ma planowania. Rzetelność polega na tanim wyborze właściwego projektu. Proponuj warianty, o które użytkownik nie prosił, odrzucaj jedno podejście i próbuj innego.

1. Określ decyzję, dla której powstaje prototyp: który układ, która interakcja, która gęstość informacji, a w przypadku wyboru wymagającego eksperymentu — które zachowanie, które czasy działania lub które podejście. Brak decyzji oznacza brak prototypu. Skieruj pracę do playbooka Feature.
2. Gdy przestrzeń projektowa jest otwarta, zbierz materiały odniesienia. Wyszukaj istniejące rozwiązania, podsumuj w formie tablicy inspiracji motywy, palety i układy, a przed rozpoczęciem budowy pozwól użytkownikowi wybrać kierunki. Pomiń ten krok, gdy kierunek jest ustalony.
3. Buduj jednorazowy prototyp w odizolowanym katalogu roboczym, oddzielonym od produkcyjnego kodu źródłowego. Przy decyzji wizualnej użyj czystego HTML/CSS/JS lub najlżejszego zestawu technologii, który pokaże pomysł, zależności z CDN oraz serwera deweloperskiego z automatycznym przeładowywaniem. Przy decyzji dotyczącej zachowania lub czasu działania użyj najmniejszego skryptu, który sprawdza dane pytanie. Bez produkcyjnego frameworka, bez testów, bez abstrakcji.
4. Porównując alternatywy, zbuduj je pod jednym przełącznikiem (przyciski lub naciśnięcie klawisza) i opisz każdy wariant. To tania realizacja skilla zasady **exhaust-the-design-space**.
5. Zweryfikuj w odpowiednim interfejsie. Przy decyzji wizualnej wykonaj zrzut ekranu każdego wariantu za pomocą skilla sterującego i przeprowadź interakcję. Przy decyzji dotyczącej zachowania lub czasu działania obserwuj to, o czym decydujesz, zapisując czasy w logach, wypisując wynik lub śledząc renderowanie. Testem jest tutaj obserwacja, a nie asercja.
6. Przedstaw alternatywy, kompromisy i rekomendację. Wynikiem jest decyzja oraz jednorazowy artefakt, a nie kod nadający się do dostarczenia. Wybrany kierunek przekaż do **Feature** (lub do `architect`, aby określić strukturę) w celu właściwej implementacji.

**Odpowiedź:** zbadane warianty, dowody (zrzuty ekranu przy decyzji wizualnej, zaobserwowany wynik lub czas działania przy decyzji dotyczącej zachowania), kompromisy, twoja rekomendacja i ścieżka do katalogu roboczego. Napisz wprost, że prototyp jest jednorazowy.

@@pl-after
Zobacz też: [Zbadaj różne warianty projektu](site:principles/exhaust-the-design-space), [Nowa funkcja](site:playbooks/feature).

@@en-after
See also: [Exhaust the Design Space](site:principles/exhaust-the-design-space), [Feature](site:playbooks/feature).

