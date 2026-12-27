@@pl-guide
**Po co jest ten playbook.** Prowadzi od pomysłu na nową funkcjonalność do zweryfikowanego PR. Główny agent odpowiada za projekt, a pisanie kodu przekazuje subagentom.

**Kiedy go użyć.** Gdy chcesz dodać do systemu coś, czego wcześniej nie było. Na przykład: „Dodaj eksport listy faktur do pliku CSV”.

**Co daje w praktyce.** Zanim powstanie kod, agent ustala struktury danych i podział pracy. Następnie zleca implementację, sprawdza ją w działającym programie i układa zmiany w małe commity.

@@en-guide
**Purpose.** Takes an idea for a new feature to a verified PR. The main agent owns the design and delegates writing the code to subagents.

**When to use it.** When you want to add something to the system that did not exist before. For example: "Add CSV export for the invoice list."

**What it gives you.** Before any code is written, the agent decides on the data structures and the division of work. It then delegates implementation, checks the result in the running program, and organizes the changes into small commits.

@@pl
### Feature

**Ty odpowiadasz za projekt. Planuj, przeglądaj, weryfikuj.** Deleguj implementację. Zachowaj kontrolę nad całością.

1. Prześledź podsystem, którego dotyczy zmiana.
2. Użyj `architect`, aby określić strukturę rozwiązania.
3. Zapisz punkt kontrolny przepustowości (throughput checkpoint) jako cztery pozycje na liście zadań. Wymiar, który rzeczywiście nie ma zastosowania (jeden plik, brak pracy równoległej), zachowuje swoją pozycję z adnotacją `n/a: <reason>` zamiast zostać usunięty:
   - **Pierwsze kroki blokujące dalszą pracę.** Kontrole warunkujące dalszą pracę wykonuje się przed rozdzieleniem pracy.
   - **Niezależne strumienie pracy.** Rozłączne pliki, usługi lub warstwy obsługuj równolegle. Wspólne zapisy wykonuj szeregowo.
   - **Współdzielony stan modyfikowalny.** Domyślnie dziel cel pracy (skill zasady **separate-before-serializing-shared-state**). Wykonuj operacje szeregowo tylko ze względu na rzeczywiste niezmienniki.
   - **Najmniejszy bezpieczny podział.** Jeśli najlepiej sprawdzi się jeden wykonawca, podaj dlaczego.
4. Deleguj pisanie kodu subagentowi, używając skonfigurowanego modelu do nowych funkcji (domyślnie `claude-opus-5-5-xhigh-fast`), i określ dokładny zakres: ścieżki plików, nazwaną strukturę danych i sposób jej uporządkowania zgodnie z **principle-model-the-domain** (automat stanów zamiast rozproszonych wartości logicznych, tabela lub rejestr zamiast rozgałęzień, model z typami zamiast powtarzanych założeń o strukturze danych, wybrane przed napisaniem logiki przez wykonawcę) oraz kryteria sukcesu. Dobierz poziom rozumowania każdego subagenta do zadania, zgodnie z sekcją Subagents. Gdy implementacja dopuszcza kilka prawidłowych postaci (obsługa błędów, warstwa abstrakcji, struktura testów), deleguj zamiast tego przez skill **arena**, aby wykonawcy przedstawili alternatywy, a wzajemna ocena zabezpieczyła wybór. Jest to obowiązkowe: nie można tego pominąć, podając uzasadnienie, a Laziness Protocol nie ma pierwszeństwa przed tą regułą (korzyścią jest oddzielenie przeglądu od implementacji, a nie oszczędność linii kodu). Subagent, który ma zakaz uruchamiania innych agentów, spełnia ten wymóg, przejmując bezpośrednią odpowiedzialność za diff przy zachowaniu tego samego oddzielenia przeglądu. Nie odpowiadaj, że „czekasz w gotowości” na zagnieżdżonego agenta. Wprowadzaj precyzyjne zmiany; w przypadku plików wywodzących się z projektu nadrzędnego ponownie oprzyj się na jego kodzie źródłowym. Przenieś ulepszenia współdzielonych podstawowych elementów do wszystkich miejsc, które z nich korzystają, i zweryfikuj każde z nich. Rób commity często.
5. Zweryfikuj w odpowiednim interfejsie. Wynik „nierozstrzygający” lub sprawdzenie w niewłaściwym interfejsie nie oznacza zaliczenia. Zgłoś taki wynik.
6. Uporządkuj historię przez rebase w małe, ułożone w kolejności commity. Kolejne zmiany układaj w stos.
   Użyj skilla zasady **sequence-verifiable-units**: buduj, weryfikuj i zatwierdzaj commitem każdą małą część przed rozpoczęciem następnej.
7. Jeśli projekt jest sporny, użyj `interrogate` przed dostarczeniem zmian.
8. Uruchom **Opening a PR**.

Prace ściśle powiązane w kodzie (jedna funkcja, jedna migracja) trafiają do jednego właściciela, który sam zapisuje swój punkt kontrolny. Ten właściciel rozdziela pracę wewnętrznie po zakończeniu etapu blokującego. Rozdzielanie pracy na poziomie agenta nadrzędnego służy częściom, które tworzą niezależne artefakty (audyty, rozpoznania obejmujące wiele podsystemów, konkurencyjne eksperymenty). Napisz punkt kontrolny od nowa na granicach etapów. Uruchom nowego właściciela zamiast wielokrotnie przerywać pracę poprzedniemu.

**Odpowiedź:** co zbudowano, co wybrano i dlaczego, punkt kontrolny przepustowości, otwarte decyzje. Alternatywy projektowe przedstaw w tabelach.

@@pl-after
Zobacz też: [Modeluj domenę](site:principles/model-the-domain), [Dziel pracę na sprawdzalne części](site:principles/sequence-verifiable-units), [Otwieranie PR](site:playbooks/opening-a-pr).

@@en-after
See also: [Model the Domain](site:principles/model-the-domain), [Sequence work into verifiable units](site:principles/sequence-verifiable-units), [Opening a PR](site:playbooks/opening-a-pr).

