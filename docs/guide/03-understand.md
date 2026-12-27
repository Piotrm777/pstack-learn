---
title: "Rozumienie kodu"
description: "Rozumienie kodu"
---

# Rozumienie kodu

<GuideBox>

**Po co jest.** Pokazuje, jak ustalić, co kod robi teraz, dlaczego powstał w takiej postaci i jaki kontekst zachował się z wcześniejszej pracy.

**Kiedy użyć.** Przed zmianą nieznanego kodu, gdy przyczyna problemu jest niejasna lub gdy wracasz do rozpoczętej wcześniej pracy.

**Co daje w praktyce.** Otrzymujesz wyjaśnienie oparte na kodzie i historii zmian, w którym dowody są oddzielone od przypuszczeń agenta. Możesz dzięki temu nadzorować agenta, nawet jeśli zna dany kod lepiej od ciebie.


**Dlaczego i jaki jest koszt.** Jeśli agent łata objawy zamiast przyczyny źródłowej, zobacz ścieżkę [Zatrzymaj quick-fixy i błędne założenia](/quality/root-cause#sciezka-1-quick-fix) z gotowym testem regresyjnym.

</GuideBox>

## Tłumaczenie

Edytowanie kodu, którego nie rozumiesz, prowadzi do dostarczania subtelnych regresji i dotyczy to zarówno agenta, jak i ciebie. Agenci zwykle zawodzą na jeden z dwóch sposobów. Błędnie rozumieją, czego chcesz, albo nie mają kontekstu potrzebnego do prawidłowego wykonania pracy. Pierwszym problemem zajmuje się sekcja [Co umieścić w prompcie](/guide/02-poteto-mode#what-goes-in-a-prompt). Ta strona zajmuje się drugim.

pstack daje ci cztery sposoby poznania kodu. `/how` wyjaśnia, co kod robi teraz. `/why` odkrywa powody, dla których ma taki kształt. `/teach` łączy oba w jedno wyjaśnienie. `/recall` odtwarza twój własny ostatni kontekst dotyczący danego tematu. Każdy z nich sprawia też, że agent wyjaśnia swoje rozumowanie słowami, które możesz sprawdzić. W ten sposób nadzorujesz agenta, który może znać kod lepiej od ciebie.

![Detektywka bada przez lupę plan maszyny, a roboty przynoszą akta sprawy; tablica dowodowa za nią łączy wskazówki w grupach /how i /why.](/guide-images/understanding.jpg)

### Zacznij od rozpoznania bez wprowadzania zmian {#start-with-a-read-only-investigation}

Gdy przyczyna jest niejasna, poproś o ustalenia, a nie o poprawkę:

```text
/poteto-mode investigate why background jobs time out every few hours. give me what we know, what data you used, and your best hypotheses. don't change any code yet.
```

„don't change any code yet” kieruje to zadanie do [playbooka Investigation](/playbooks/investigation). Śledzi on kod, dodaje `/why` przy pytaniach o motywację i zwraca wyjaśnienie ze źródłami. Przy wyborze między opcjami zwraca rekomendację z tabelą zalet i wad. Pytanie o to, jakich danych użył agent, sprawia, że oddziela on dowody od przypuszczeń. Gdy ustalenia wskazują poprawkę, rozpocznij ją jako nowe zadanie.

### Prześledź działanie przez `/how` {#trace-behavior-with-how}

```text
/how do we dedupe notifications? is there an n+1 when we look up subscribers?
```

Zadaj pytanie, które naprawdę masz. [`/how`](/skills/how) czyta kod i odpowiada na poziomie starszego inżyniera wprowadzającego cię w podsystem, opisując przebieg działania programu, kluczowe typy i nieoczywiste elementy. Uruchamia jednego subagenta tylko do odczytu, który bada kod i pisze wyjaśnienie.

### Odkryj historię przez `/why` {#dig-up-history-with-why}

```text
/why was the retry limit set to five? does the reason still hold?
```

[`/why`](/skills/why) odpowiada na podstawie zapisanej historii, a nie kodu. Czyta commity i dyskusje w PR, które wprowadziły kod i każdą późniejszą zmianę, a gdy tych śladów jest mało, sprawdza inne źródła. Odpowiedź cytuje to, co napisali autorzy, oznacza własne wnioski agenta jako wnioski i mówi, na co zapisana historia nie odpowiada, ponieważ „nikt nie zapisał dlaczego” samo w sobie jest odpowiedzią.

Oba skille naturalnie się łączą. `do why first then how` to dobry prompt, gdy podejrzewasz, że historia wyjaśnia bałagan.

### Zrozum naprawdę przez `/teach` {#actually-understand-it-with-teach}

```text
/teach me how this PR changes retries. convince me it fixes the cause and not the symptom.
```

[`/teach`](/skills/teach) przydaje się, gdy podsumowanie nie wystarcza. Uruchamia `/how` i `/why`, przy małej zmianie być może tylko jeden z nich, i łączy ustalenia w proste wyjaśnienie budowane diagram po diagramie. Warto ponownie używać sformułowania „convince me”. Zamienia ono wyjaśnienie w argument, który możesz sprawdzić, zamiast w zwiedzanie kodu.

Działa też w odniesieniu do własnych wyborów agenta:

```text
/teach me why you implemented it this way and not with a queue. what did you trade off, and why?
```

Uczenie pomaga agentowi tak samo jak tobie. Agent, który musi wyjaśnić swoją pracę, musi przeczytać kod i poprzeć każde twierdzenie dowodami, zamiast pewnie je wypowiedzieć i przejść dalej.

### Odtwórz własny kontekst przez `/recall` {#rebuild-your-own-context-with-recall}

```text
/recall catch me up on the export work from last week
```

[`/recall`](/skills/recall) przeszukuje twoje ostatnie czaty oraz wspólne zapisy (zgłoszenia, wcześniejsze poprawki, nadal występujące błędy) i zwraca krótką informację o bieżącym stanie i następnych krokach. Twoje stare czaty zawierają kontekst, którego nie ma nowy agent, więc nową pracę nad starym tematem zacznij od wczytania tego kontekstu, a dopiero potem przekaż nowe informacje:

```text
/recall my work on the virtualized list from yesterday, then read this bug report.
```

Jeśli chcesz wznowić jeden konkretny czat, służy do tego opisany poniżej playbook Session pickup, a nie `/recall`.

### Przejmij wcześniejszą pracę przez Session pickup {#take-over-prior-work-with-session-pickup}

Gdy inny agent (lub ty w zeszłym tygodniu) zostawił gałąź w trakcie pracy:

```text
/poteto-mode take over this branch. read the decision log, figure out what's done, and continue from there. don't redo finished work.
```

[Playbook Session pickup](/playbooks/session-pickup) traktuje wcześniejsze zapisy jako miarodajne. Odtwarza stan gałęzi i podjęte decyzje, wskazuje punkt wznowienia i weryfikuje odziedziczone twierdzenia względem pierwotnego celu, zamiast wyprowadzać wszystko od nowa.

**Pułapka:** nie pomijaj skilli z tej strony, bo „agent i tak przeczyta kod”. Agent, który zaczyna edycję bez prześledzenia działania systemu, zwykle naprawia objaw w pierwszym prawdopodobnym miejscu. Użycie najpierw `/how` jest tańsze niż drugi błąd.

Dalej: [Projektowanie zmiany](/guide/04-design).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/03-understand.md</div>

<<< @/sources/docs/guide/03-understand.md {md}

</details>
