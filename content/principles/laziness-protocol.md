@@pl-guide
**Po co jest ta zasada.** Ogranicza ilość kodu i liczbę miejsc, w których podejmowana jest ta sama decyzja. Agent ma rozwiązać problem najmniejszą możliwą zmianą.

**Kiedy jej użyć.** Podczas porządkowania kodu, oceny wielkości zmian oraz wtedy, gdy pojawia się pomysł dodania nowej warstwy lub abstrakcji.

**Co daje w praktyce.** Jeśli trzy komponenty osobno sprawdzają, czy użytkownik jest administratorem, agent ustala to w jednym miejscu i przekazuje dalej gotowy wynik. Nie tworzy przy tym dodatkowych klas ani interfejsów.

@@en-guide
**Purpose.** Limits the amount of code and the number of places where the same decision is made. The agent solves the problem with the smallest possible change.

**When to use it.** When cleaning up code, assessing the size of a change, or considering a new layer or abstraction.

**What it gives you.** If three components each check whether a user is an administrator, the agent makes that decision in one place and passes the result along. It does not create extra classes or interfaces to do so.

@@pl
### Opis

Stosuj podczas refaktoryzacji, oceny rozmiaru diffa lub gdy masz pokusę dodania abstrakcji, warstw albo przekazywania sygnałów przez kolejne elementy. Preferuj usuwanie i najmniejszą zmianę rozwiązującą problem.

### Laziness Protocol — protokół lenistwa

- **Konsoliduj decyzje.** Nie powtarzaj tego samego wyboru w kilku miejscach. Umieść go w jednym źródle prawdy i przekazuj wynik jako prostą flagę.
- **Minimalizuj diff.** Wprowadź najmniejszą zmianę, która rozwiązuje problem. Mniej linii jest lepsze niż „elegancki” kod szablonowy.

@@pl-after
Zobacz też: [Usuń, zanim dodasz](site:principles/subtract-before-you-add), [Zmniejsz wysiłek czytelnika](site:principles/minimize-reader-load).

@@en-after
See also: [Subtract Before You Add](site:principles/subtract-before-you-add), [Minimize Reader Load](site:principles/minimize-reader-load).

