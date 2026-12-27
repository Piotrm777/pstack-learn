@@pl-guide
**Po co jest.** Prowadzi przez pierwsze prawdziwe zadanie z pstack, od instalacji do pracy bez nadzoru.

**Kiedy użyć.** Gdy zaczynasz korzystać z pstack. Za pierwszym razem czytaj rozdziały po kolei, później możesz wracać do pojedynczych rozdziałów.

**Co daje w praktyce.** Uczysz się opisywać agentowi cel i sposób sprawdzenia wyniku, zamiast ręcznie wybierać każdy skill.

@@en-guide
**Purpose.** Walks you through a first real task with pstack, from installation to unattended work.

**When to use.** When you are starting with pstack. Read the chapters in order the first time; afterwards, you can return to individual chapters.

**In practice.** You learn to give the agent a goal and a way to check the result, instead of choosing every skill yourself.

@@pl
pstack działa najlepiej, gdy przestajesz szczegółowo kontrolować każdy ruch agenta. Opisujesz, czego chcesz i po czym poznasz, że praca jest skończona. `/poteto-mode` wybiera playbook, uruchamia pozostałe skille, gdy wymagają tego kroki, i pokazuje ci dowody. Ten przewodnik uczy tego nawyku na realistycznych promptach.

Oto czego się nauczysz:

1. [Instalacja i konfiguracja pstack](./01-setup.md). Zainstaluj wtyczkę i wybierz modele.
2. [Kierowanie pracy przez `/poteto-mode`](./02-poteto-mode.md). Podaj cel i zobacz, jak wybiera playbook.
3. [Rozumienie kodu](./03-understand.md). Rozpoznanie bez wprowadzania zmian, a następnie `/how`, `/why`, `/teach` i `/recall`, zanim cokolwiek zmienisz.
4. [Projektowanie zmiany](./04-design.md). `/architect`, `/arena`, `/swarm`, `/interrogate`, prototypy i plany, zanim kod utrwali określony kształt.
5. [Budowanie i porządkowanie zmiany](./05-build-and-clean.md). Playbooki do budowania kodu, `/tdd`, `/unslop` i `/no-comments`.
6. [Weryfikacja i dostarczanie zmian](./06-verify-and-ship.md). Udowodnij zachowanie w prawdziwej aplikacji, formalnie zweryfikuj to, do czego testy rzadko docierają, sprawdź liczby przez `/benchmark-checklist`, a następnie otwórz PR o wąskim zakresie i doprowadź go do scalenia.
7. [Praca podczas twojego snu](./07-overnight.md). Zaufanie przed uruchamianiem pętli, ustalenia na czas nocnej pracy, dziennik decyzji, który możesz skontrolować, oraz projekty i automatyzacje wykraczające poza pracę jednego agenta.
8. [Kierowanie agentem za pomocą nazw zasad](./08-principles.md). 24 nazwy, które zmieniają kierunek pracy agenta w trakcie zadania.
9. [Dostosowanie do siebie](./09-make-it-yours.md). Twój własny tryb, `/correct` dla powtarzających się błędów i sposób testowania zmiany skilla.
10. [Przepisy i pułapki](./10-recipes-and-pitfalls.md). Prompty do skopiowania i błędy, których należy unikać.

Za pierwszym razem czytaj strony po kolei. Później każdą stronę można czytać niezależnie.

Gdy utkniesz lub nie wiesz, który skill pasuje, wpisz [`/poteto-help`](../../skills/poteto-help/SKILL.md) wraz ze swoim pytaniem:

[[copy-code-1]]

Odpowiada, daje ci prompt do wysłania i podaje odnośnik do skilla lub strony przewodnika, z których pochodzi odpowiedź. Nie rozpoczyna pracy, ponieważ uruchomienie pstack zużywa rzeczywiste tokeny, więc wysyłasz prompt, gdy jesteś gotowy. Działa tylko wtedy, gdy go wpiszesz.

### Jeśli zapamiętasz tylko jedną rzecz

Podaj agentowi własnymi słowami cel i sposób jego sprawdzenia:

[[copy-code-2]]

Nie musisz podawać nazwy playbooka ani wymieniać skilli. „repro first” i wynik, który da się sprawdzić, to wszystkie wskazówki, których `/poteto-mode` potrzebuje do pokierowania pracą. Dopasowuje playbook Bug fix, kopiuje kroki do listy zadań i wywołuje odpowiednie skille w miarę wykonywania kolejnych kroków.

Dalej: [Instalacja i konfiguracja pstack](./01-setup.md).
