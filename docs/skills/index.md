---
title: "Skille narzędziowe"
description: "Skille narzędziowe"
---

# Skille narzędziowe

<span class="doc-tag">Skille narzędziowe · pstack 0.15.51</span>

<GuideBox>

**Po co są skille narzędziowe.** Skill narzędziowy określa, jak agent ma wykonać konkretną czynność: wyjaśnić kod, zaprojektować zmianę, rozdzielić pracę, sprawdzić wynik lub poprawić tekst.

**Kiedy ich użyć.** Opisz cel w trybie `/poteto-mode`, a agent sam użyje potrzebnych skilli. Możesz też wywołać konkretny skill bezpośrednio, na przykład `/how`. Jeśli nie wiesz, który wybrać, zapytaj `/poteto-help`.

**Co daje w praktyce.** Każda czynność ma określony przebieg i oczekiwany wynik. Wyjaśnienie opiera się na kodzie lub historii zmian, a weryfikacja kończy się dowodami z działania programu.

</GuideBox>

<SectionHero section="skills" />

## Jak działają skille narzędziowe {#how-tool-skills-work}

W pstack 0.15.51 jest 35 skilli narzędziowych. Każdy znajduje się w osobnym katalogu `skills/<name>/` i ma główny plik `SKILL.md`. Niektóre zawierają dodatkowe materiały w katalogu `references/`, na przykład przykłady map funkcji lub wskazówki dotyczące pisania promptów. Strony tego przewodnika obejmują te dodatkowe pliki.

[Playbooki](/playbooks/) określają **kolejność kroków**, a skille narzędziowe określają, **jak wykonać dany krok**. Gdy zmiana przekracza granicę jednej funkcji, agent używa [`architect`](/skills/architect). Gdy trzeba porównać konkurencyjne rozwiązania, uruchamia [`arena`](/skills/arena), a przy pracy równoległej [`swarm`](/skills/swarm). W trakcie tych czynności kieruje się [zasadami](/principles/).

### Uruchamianie {#invocation}

- **W ramach playbooka.** [`/poteto-mode`](/entry/poteto-mode) uruchamia większość skilli wtedy, gdy wymagają tego jego kroki. Nie uruchamia jednak każdego skilla.
- **Bezpośrednio.** Wpisz polecenie z ukośnikiem, na przykład `/interrogate`, gdy chcesz uzyskać więcej lub mniej, niż daje playbook. W dobrym prompcie nie trzeba wymieniać całej sekwencji skilli.
- **Na podstawie słów użytkownika.** Tylko [`/setup-pstack`](/skills/setup-pstack) wczytuje się na podstawie słów użytkownika. Pozostałe wymagają wywołania przez użytkownika lub przez `/poteto-mode`.

### Od czego zacząć {#getting-started}

| Sytuacja | Zacznij od |
|---|---|
| Konfigurujesz pstack po raz pierwszy | [`setup-pstack`](/skills/setup-pstack) |
| Chcesz zrozumieć nieznany podsystem | [`how`](/skills/how), następnie [`why`](/skills/why) |
| Projektujesz zmianę obejmującą kilka modułów | [`architect`](/skills/architect) |
| Chcesz sprawdzić zmianę przed scaleniem | [`interrogate`](/skills/interrogate) i [`blast-radius`](/skills/blast-radius) |
| Projekt nie ma sposobu sterowania aplikacją przez agenta | [`create-verification-skill`](/skills/create-verification-skill) |
| Chcesz dostosować pstack do własnego stylu pracy | [`automate-me`](/skills/automate-me) |

## Katalog skilli narzędziowych {#catalog}

Podział na siedem kategorii ułatwia przeglądanie listy. Każda strona zawiera omówienie, pełne polskie tłumaczenie i zwijany angielski oryginał.

### Zrozumienie kodu i kontekstu {#skills-understand}

<CatalogGrid section="skills" category="understand" />

### Formułowanie zadań {#skills-frame}

<CatalogGrid section="skills" category="frame" />

### Projektowanie i praca równoległa {#skills-design}

<CatalogGrid section="skills" category="design" />

### Przegląd i jakość kodu {#skills-review}

<CatalogGrid section="skills" category="review" />

### Weryfikacja i ślad decyzji {#skills-verify}

<CatalogGrid section="skills" category="verify" />

### Pisanie i komunikacja {#skills-writing}

<CatalogGrid section="skills" category="writing" />

### Konfiguracja i dostosowanie pstack {#skills-setup}

<CatalogGrid section="skills" category="setup" />

## Powiązane strony {#related}

- [Agenci](/agents/poteto-agent): subagenci, którym skille przekazują pracę.
- [Architektura czterech warstw](/structure/architecture): miejsce skilli narzędziowych w całym pstack.
- [Claude Code](/entry/claude-code): odpowiedniki narzędzi i poleceń w innym harnessie.
