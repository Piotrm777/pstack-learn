@@pl-guide
**Po co jest ta zasada.** Wymaga bezpośredniego dowodu, że zadanie zostało wykonane. Deklaracja agenta, czas zapisu pliku czy sama kompilacja nie wystarczą.

**Kiedy jej użyć.** Po zakończeniu każdego zadania, zanim agent uzna je za ukończone.

**Co daje w praktyce.** Po dodaniu przycisku eksportu agent klika go w uruchomionej aplikacji i sprawdza pobrany plik. Jeśli kontrola się nie powiedzie, najpierw sprawdza, czy sam sposób sprawdzania był prawidłowy.

@@en-guide
**Purpose.** Requires direct evidence that a task was completed. An agent's claim, a file timestamp, or successful compilation alone is not enough.

**When to use it.** After completing any task, before the agent declares it done.

**What it gives you.** After adding an export button, the agent clicks it in the running application and checks the downloaded file. If the check fails, it first examines whether the checking method itself was correct.

@@pl
### Opis

Stosuj po zakończeniu zadania, zanim ogłosisz je za ukończone. Weryfikuj na rzeczywistym artefakcie (uruchom funkcję, odczytaj faktyczną wartość, sprawdź diff), a nie na zamienniku, deklaracji wykonawcy ani stwierdzeniu „kod się kompiluje”.

### Prove It Works — udowodnij, że działa

Weryfikuj każdy wynik, sprawdzając bezpośrednio rzeczywisty obiekt: uruchom funkcję, odczytaj faktyczną wartość, sprawdź diff. Zamienniki (czasy modyfikacji plików, deklaracje wykonawców, wyniki z pamięci podręcznej, „kod się kompiluje”) się nie liczą. Gdy kontrola zakończy się niepowodzeniem, najpierw podejrzewaj metodę obserwacji, a dopiero potem system.

Automatyzuj kontrolę skryptem, gdy możesz. Deterministyczny skrypt, który ponownie wykonuje porównanie, jest lepszy niż jednorazowe sprawdzenie. Przechowuj jego wynik tam, gdzie człowiek może go zobaczyć, i zatwierdzaj go commitem tylko wtedy, gdy ślad kontroli musi być później możliwy do skontrolowania.

@@pl-after
Zobacz też: [Zbuduj narzędzie](site:principles/build-the-lever), [Testuj zachowanie, nie implementację](site:principles/test-behavior-not-implementation).

@@en-after
See also: [Build the Lever](site:principles/build-the-lever), [Test Behavior, Not Implementation](site:principles/test-behavior-not-implementation).

