@@pl-guide
**Po co jest.** Pokazuje, jak ustalić, co kod robi teraz, dlaczego powstał w takiej postaci i jaki kontekst zachował się z wcześniejszej pracy.

**Kiedy użyć.** Przed zmianą nieznanego kodu, gdy przyczyna problemu jest niejasna lub gdy wracasz do rozpoczętej wcześniej pracy.

**Co daje w praktyce.** Otrzymujesz wyjaśnienie oparte na kodzie i historii zmian, w którym dowody są oddzielone od przypuszczeń agenta. Możesz dzięki temu nadzorować agenta, nawet jeśli zna dany kod lepiej od ciebie.

@@en-guide
**Purpose.** Shows how to establish what the code does now, why it took its current form, and what context remains from earlier work.

**When to use.** Before changing unfamiliar code, when the cause of a problem is unclear, or when returning to unfinished work.

**In practice.** You get an explanation based on code and history that separates evidence from the agent's guesses. This lets you supervise an agent even when it knows the code better than you do.

@@pl
Edytowanie kodu, którego nie rozumiesz, prowadzi do dostarczania subtelnych regresji i dotyczy to zarówno agenta, jak i ciebie. Agenci zwykle zawodzą na jeden z dwóch sposobów. Błędnie rozumieją, czego chcesz, albo nie mają kontekstu potrzebnego do prawidłowego wykonania pracy. Pierwszym problemem zajmuje się sekcja [Co umieścić w prompcie](./02-poteto-mode.md#what-goes-in-a-prompt). Ta strona zajmuje się drugim.

pstack daje ci cztery sposoby poznania kodu. `/how` wyjaśnia, co kod robi teraz. `/why` odkrywa powody, dla których ma taki kształt. `/teach` łączy oba w jedno wyjaśnienie. `/recall` odtwarza twój własny ostatni kontekst dotyczący danego tematu. Każdy z nich sprawia też, że agent wyjaśnia swoje rozumowanie słowami, które możesz sprawdzić. W ten sposób nadzorujesz agenta, który może znać kod lepiej od ciebie.

![Detektywka bada przez lupę plan maszyny, a roboty przynoszą akta sprawy; tablica dowodowa za nią łączy wskazówki w grupach /how i /why.](./images/understanding.jpg)

### Zacznij od rozpoznania bez wprowadzania zmian

Gdy przyczyna jest niejasna, poproś o ustalenia, a nie o poprawkę:

[[copy-code-1]]

„don't change any code yet” kieruje to zadanie do [playbooka Investigation](../../skills/poteto-mode/playbooks/investigation.md). Śledzi on kod, dodaje `/why` przy pytaniach o motywację i zwraca wyjaśnienie ze źródłami. Przy wyborze między opcjami zwraca rekomendację z tabelą zalet i wad. Pytanie o to, jakich danych użył agent, sprawia, że oddziela on dowody od przypuszczeń. Gdy ustalenia wskazują poprawkę, rozpocznij ją jako nowe zadanie.

### Prześledź działanie przez `/how`

[[copy-code-2]]

Zadaj pytanie, które naprawdę masz. [`/how`](../../skills/how/SKILL.md) czyta kod i odpowiada na poziomie starszego inżyniera wprowadzającego cię w podsystem, opisując przebieg działania programu, kluczowe typy i nieoczywiste elementy. Uruchamia jednego subagenta tylko do odczytu, który bada kod i pisze wyjaśnienie.

### Odkryj historię przez `/why`

[[copy-code-3]]

[`/why`](../../skills/why/SKILL.md) odpowiada na podstawie zapisanej historii, a nie kodu. Czyta commity i dyskusje w PR, które wprowadziły kod i każdą późniejszą zmianę, a gdy tych śladów jest mało, sprawdza inne źródła. Odpowiedź cytuje to, co napisali autorzy, oznacza własne wnioski agenta jako wnioski i mówi, na co zapisana historia nie odpowiada, ponieważ „nikt nie zapisał dlaczego” samo w sobie jest odpowiedzią.

Oba skille naturalnie się łączą. `do why first then how` to dobry prompt, gdy podejrzewasz, że historia wyjaśnia bałagan.

### Zrozum naprawdę przez `/teach`

[[copy-code-4]]

[`/teach`](../../skills/teach/SKILL.md) przydaje się, gdy podsumowanie nie wystarcza. Uruchamia `/how` i `/why`, przy małej zmianie być może tylko jeden z nich, i łączy ustalenia w proste wyjaśnienie budowane diagram po diagramie. Warto ponownie używać sformułowania „convince me”. Zamienia ono wyjaśnienie w argument, który możesz sprawdzić, zamiast w zwiedzanie kodu.

Działa też w odniesieniu do własnych wyborów agenta:

[[copy-code-5]]

Uczenie pomaga agentowi tak samo jak tobie. Agent, który musi wyjaśnić swoją pracę, musi przeczytać kod i poprzeć każde twierdzenie dowodami, zamiast pewnie je wypowiedzieć i przejść dalej.

### Odtwórz własny kontekst przez `/recall`

[[copy-code-6]]

[`/recall`](../../skills/recall/SKILL.md) przeszukuje twoje ostatnie czaty oraz wspólne zapisy (zgłoszenia, wcześniejsze poprawki, nadal występujące błędy) i zwraca krótką informację o bieżącym stanie i następnych krokach. Twoje stare czaty zawierają kontekst, którego nie ma nowy agent, więc nową pracę nad starym tematem zacznij od wczytania tego kontekstu, a dopiero potem przekaż nowe informacje:

[[copy-code-7]]

Jeśli chcesz wznowić jeden konkretny czat, służy do tego opisany poniżej playbook Session pickup, a nie `/recall`.

### Przejmij wcześniejszą pracę przez Session pickup

Gdy inny agent (lub ty w zeszłym tygodniu) zostawił gałąź w trakcie pracy:

[[copy-code-8]]

[Playbook Session pickup](../../skills/poteto-mode/playbooks/session-pickup.md) traktuje wcześniejsze zapisy jako miarodajne. Odtwarza stan gałęzi i podjęte decyzje, wskazuje punkt wznowienia i weryfikuje odziedziczone twierdzenia względem pierwotnego celu, zamiast wyprowadzać wszystko od nowa.

**Pułapka:** nie pomijaj skilli z tej strony, bo „agent i tak przeczyta kod”. Agent, który zaczyna edycję bez prześledzenia działania systemu, zwykle naprawia objaw w pierwszym prawdopodobnym miejscu. Użycie najpierw `/how` jest tańsze niż drugi błąd.

Dalej: [Projektowanie zmiany](./04-design.md).
