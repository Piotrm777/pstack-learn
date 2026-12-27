@@pl-guide
**Po co jest ta zasada.** Ustala kolejność pracy: najpierw dane i wspólne podstawy, potem logika. Dobrze dobrane struktury danych upraszczają cały kod, który z nich korzysta.

**Kiedy jej użyć.** Przed rozpoczęciem implementacji, zwłaszcza gdy kilka części programu będzie korzystać z tych samych danych lub działać równocześnie.

**Co daje w praktyce.** Przed dodaniem obsługi rezerwacji agent określa, jak zapisać rezerwację i kto będzie ją odczytywał. Sprawdza, co się stanie, gdy dwa procesy zmienią ją jednocześnie, a następnie przygotowuje wspólne typy i testy.

@@en-guide
**Purpose.** Sets the order of work: data and shared foundations first, then logic. Well-chosen data structures simplify all the code that uses them.

**When to use it.** Before starting implementation, especially when several parts of a program will use the same data or run concurrently.

**What it gives you.** Before adding reservation handling, the agent decides how to store a reservation and who will read it. It checks what happens if two processes change it at the same time, then prepares shared types and tests.

@@pl
### Opis

Stosuj przed napisaniem logiki: przy wyborze podstawowych typów i struktur danych, ustalaniu kolejności prac nad szkieletem i funkcjami oraz pytaniu, co współdzielą równolegle działające podmioty. Dobrze zaprojektuj struktury danych, aby dalszy kod stał się oczywisty.

### Foundational Thinking — myślenie o podstawach

Dobrze określ strukturę danych przed napisaniem logiki. Wcześnie zdefiniuj podstawowe typy, prześledź każdy sposób dostępu do danych i wybierz struktury odpowiadające dominującym ścieżkom. Stosuj DRY (nie powtarzaj się) do struktury, a nie do każdej linii.

Zanim zaczniesz współdzielić stan między podmiotami, zapytaj, co się stanie, jeśli inny podmiot zmodyfikuje go współbieżnie. Jeśli odpowiedź nie brzmi „nic”, odizoluj ten stan.

Najpierw szkielet. Wszystko, co pomaga na każdym późniejszym etapie (CI, testy, współdzielone typy), powstaje najpierw, po usunięciu martwego kodu. Utrzymuj małe commity służące jednemu celowi.

@@pl-after
Zobacz też: [Modeluj domenę](site:principles/model-the-domain), [Rozdzielaj współdzielony stan przed szeregowaniem](site:principles/separate-before-serializing-shared-state).

@@en-after
See also: [Model the Domain](site:principles/model-the-domain), [Separate Before Serializing Shared State](site:principles/separate-before-serializing-shared-state).

