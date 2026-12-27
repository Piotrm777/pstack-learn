---
title: "Playbooki"
description: "Jak działają playbooki w pstack 0.15.51, jak /poteto-mode wybiera playbook i katalog wszystkich 22 playbooków."
---

# Playbooki

<span class="doc-tag">Playbooki · pstack 0.15.51</span>

<GuideBox>

**Po co są playbooki.** Playbook to zapisany proces pracy dla określonego rodzaju zadania. Określa kolejność kroków, sposób sprawdzenia wyniku i to, co agent ma zawrzeć w odpowiedzi.

**Kiedy ich użyć.** Opisz cel w trybie `/poteto-mode`. Nie musisz znać nazw playbooków: agent sam dopasuje jeden z nich do zadania.

**Co daje w praktyce.** To samo zadanie przebiega w przewidywalny sposób. Rozpoznanie problemu kończy się wyjaśnieniem, naprawa błędu zweryfikowaną poprawką, a dostarczanie zmian scaleniem tylko niezależnie sprawdzonych PR.

</GuideBox>

<SectionHero section="playbooks" />

## Jak działają playbooki {#how-playbooks-work}

W pstack 0.15.51 są 22 playbooki. Każdy znajduje się w osobnym pliku w katalogu `skills/poteto-mode/playbooks/`. Czat, w którym wywołujesz [`/poteto-mode`](/entry/poteto-mode), sam wykonuje wybrany playbook. Gdy krok wymaga pomocy, agent uruchamia subagenta typu `poteto-agent`, chyba że dany skill prowadzący własny proces pracy, taki jak `interrogate` lub `swarm`, określa inny typ.

Większość playbooków zaczyna się od wskazania, za co odpowiada agent, a kończy opisem oczekiwanej odpowiedzi. W trakcie pracy agent korzysta ze skilli narzędziowych, na przykład `architect` do zaprojektowania zmiany obejmującej więcej niż jedną funkcję. Decyzje podejmuje zgodnie z [zasadami](/principles/).

Playbooki mogą przekazywać sobie pracę. Rozpoznanie, które prowadzi do zmiany w kodzie, wraca do użytkownika i przechodzi do naprawy błędu lub nowej funkcji. Playbooki zmieniające kod kończą się zwykle playbookiem [Otwieranie PR](/playbooks/opening-a-pr).

## Jak `/poteto-mode` wybiera playbook {#choosing-a-playbook}

1. **Określa cel.** W odpowiedzi na pierwszą wiadomość agent powtarza własnymi słowami cel użytkownika i najmniejszą zmianę, która go spełnia.
2. **Uwzględnia zasady.** Sekcja zasad w `poteto-mode` stanowi podstawę decyzji o tym, kiedy zastosować poszczególne instrukcje.
3. **Dopasowuje zadanie.** Agent porównuje zadanie z dostępnymi playbookami i otwiera plik `playbooks/<title>.md`, gdzie tytuł jest zapisany małymi literami z łącznikami.
4. **Tworzy listę zadań.** Zanim zacznie, kopiuje kroki playbooka do narzędzia obsługującego listę zadań. Następnie wywołuje kolejne skille wtedy, gdy wymagają tego kroki.
5. **Obsługuje pozostałe przypadki.** Duża praca, praca przekrojowa, praca bez nadzoru lub zadanie, do którego nie pasuje żaden playbook, trafiają do skilla `figure-it-out`, który projektuje proces pracy dla tego zadania.

<FlowDiagram name="routing" />

| Co opisujesz | Wybierany playbook |
|---|---|
| Pytanie, które nie wymaga zmiany kodu | [Rozpoznanie problemu](/playbooks/investigation) |
| Nieprawidłowe działanie programu | [Naprawa błędu](/playbooks/bug-fix) |
| Nowe zachowanie systemu | [Nowa funkcja](/playbooks/feature) |
| Zmiana wyłącznie struktury kodu | [Refaktoryzacja](/playbooks/refactoring) |
| Zmierzony spadek wydajności | [Problem z wydajnością](/playbooks/perf-issue) |

### Jak opisać zadanie {#writing-a-prompt}

Napisz, co chcesz osiągnąć i po czym poznać, że praca jest skończona. Dodaj znane objawy oraz ograniczenia, na przykład „na razie nie zmieniaj kodu”.

```text
/poteto-mode po zapisaniu formularza znika wybrana data. Najpierw odtwórz błąd, potem go napraw i pokaż wynik przed poprawką i po niej.
```

W tym przykładzie agent wybierze [Naprawę błędu](/playbooks/bug-fix). Więcej przykładów znajdziesz w rozdziale [Codzienna praca z poteto-mode](/guide/02-poteto-mode).

## Katalog playbooków {#catalog}

Podział na kategorie ułatwia przeglądanie listy. Każda strona zawiera omówienie, pełne polskie tłumaczenie i zwijany angielski oryginał.

### Rozpoznanie i diagnostyka {#playbooks-diagnosis}

<CatalogGrid section="playbooks" category="diagnosis" />

### Tworzenie i zmienianie kodu {#playbooks-changes}

<CatalogGrid section="playbooks" category="changes" />

### Wydajność {#playbooks-performance}

<CatalogGrid section="playbooks" category="performance" />

### Skille i ewaluacja {#playbooks-skills}

<CatalogGrid section="playbooks" category="skills" />

### Pull requesty i dostarczanie zmian {#playbooks-delivery}

<CatalogGrid section="playbooks" category="delivery" />

### Planowanie i praca autonomiczna {#playbooks-autonomy}

<CatalogGrid section="playbooks" category="autonomy" />

### Sesje i porządkowanie środowiska {#playbooks-sessions}

<CatalogGrid section="playbooks" category="sessions" />

## Powiązane strony {#related}

- [Zasady](/principles/): 24 reguły, które kierują decyzjami agenta we wszystkich playbookach.
- [Cykl zadania](/structure/lifecycle): przebieg pracy od polecenia użytkownika do końcowej odpowiedzi.
