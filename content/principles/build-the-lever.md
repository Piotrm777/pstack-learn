@@pl-guide
**Po co jest ta zasada.** Zamienia ręczną pracę w małe narzędzie, które wykonuje zadanie albo sprawdza jego wynik. Recenzent może uruchomić to narzędzie ponownie.

**Kiedy jej użyć.** Przy każdej nietrywialnej edycji, migracji, analizie lub kontroli, nawet jeśli zadanie występuje tylko raz.

**Co daje w praktyce.** Aby zmienić sposób wywoływania API, agent najpierw ręcznie poprawia jeden plik. Potem pisze skrypt, sprawdza go na tym samym pliku i dopiero wtedy przetwarza pozostałe.

@@en-guide
**Purpose.** Turns manual work into a small tool that performs the task or checks its result. A reviewer can run that tool again.

**When to use it.** For any non-trivial edit, migration, analysis, or check, even if the task occurs only once.

**What it gives you.** To change how an API is called, the agent first edits one file by hand. It then writes a script, checks it on the same file, and only then processes the rest.

@@pl
### Opis

Stosuj do każdej nietrywialnej pracy, nie tylko do pracy masowej: edycji, migracji, analiz, kontroli. Zbuduj narzędzie, które wykona tę pracę lub udowodni jej poprawność (codemod, skrypt, generator albo skill, według którego postępują twoje subagenty), zamiast pracować ręcznie. Narzędzie jest artefaktem, który recenzent może uruchomić ponownie.

### Build the Lever — zbuduj narzędzie

Gdy praca nie jest trywialna, zbuduj narzędzie, które ją wykona (codemod, czyli skrypt automatycznie przekształcający kod, skrypt, generator lub kontrolę możliwą do ponownego uruchomienia), zamiast robić to ręcznie. Kryterium jest trywialność, a nie powtarzalność. Pomijaj narzędzie tylko przy kilku oczywistych edycjach.

- Pierwszą część wykonaj ręcznie, następnie zbuduj narzędzie i udowodnij jego działanie, uruchamiając je ponownie na tej części. Spraw, aby ponowne uruchamianie było bezpieczne.
- Deterministyczne narzędzie jest lepsze niż rozdzielenie pracy między agentów. Gdy jednak rozdzielasz pracę, zapisz sposób wykonania, kontrakt weryfikacji i ograniczenia jako jeden skill, który wykonawcy czytają i którego nie mogą edytować.
- Zastosowanie tej zasady daje w wyniku plik. Brak skryptu, codemodu, generatora lub skilla dla wykonawców w diffie oznacza, że jej nie zastosowałeś. Zatwierdź go commitem, gdy praca będzie trwała dłużej niż sesja.
- Zbuduj najmniejszy skrypt, który wykonuje zadanie lub udowadnia jego poprawność, nigdy framework.

@@pl-after
Zobacz też: [Twórz operacje idempotentne](site:principles/make-operations-idempotent), [Zapisuj wnioski w strukturze](site:principles/encode-lessons-in-structure).

@@en-after
See also: [Make Operations Idempotent](site:principles/make-operations-idempotent), [Encode Lessons in Structure](site:principles/encode-lessons-in-structure).

