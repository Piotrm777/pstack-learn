---
title: "Zasady"
description: "Jak 24 zasady inżynieryjne pstack 0.15.51 kierują decyzjami agenta we wszystkich playbookach i skillach."
---

# Zasady

<span class="doc-tag">Zasady · pstack 0.15.51</span>

<GuideBox>

**Po co są zasady.** Zasady określają, jak agent ma rozstrzygać powtarzające się problemy inżynieryjne: ile kodu napisać, jak zaprojektować dane, czym udowodnić poprawność i kiedy przekazać pracę subagentom.

**Kiedy ich użyć.** Agent stosuje je samodzielnie w trybie `/poteto-mode`. Możesz też użyć nazwy zasady, aby krótko skorygować kierunek jego pracy.

**Co daje w praktyce.** Różne playbooki i skille prowadzą do spójnych decyzji, a w odpowiedzi agenta widzisz, która zasada wpłynęła na konkretny wybór.

</GuideBox>

<SectionHero section="principles" />

## Jak zasady kierują pracą agenta {#how-principles-work}

Playbook opisuje **kolejność kroków** dla danego zadania. Skill narzędziowy opisuje **sposób wykonania** konkretnej czynności. Zasady określają natomiast **kryteria decyzji**, które obowiązują niezależnie od wybranego procesu pracy.

Każda z 24 zasad jest osobnym skillem o nazwie zaczynającej się od `principle-`. [`/poteto-mode`](/entry/poteto-mode) zawiera ich indeks, w którym przy każdej zasadzie podano sytuację, w której ma zastosowanie. Na początku zadania wieloetapowego agent czyta ten indeks, a przed zastosowaniem zasady czyta w całości jej szczegółowy plik `SKILL.md`.

| Etap pracy | Przykładowa decyzja | Zasada |
|---|---|---|
| Planowanie nowej funkcji | Agent ustala strukturę danych przed napisaniem logiki. | [Modeluj domenę](/principles/model-the-domain) |
| Refaktoryzacja | Agent usuwa martwy kod przed wprowadzeniem nowej struktury. | [Usuń, zanim dodasz](/principles/subtract-before-you-add) |
| Delegowanie | Agent przekazuje analizę dużych plików subagentowi. | [Chroń okno kontekstu](/principles/guard-the-context-window) |
| Zakończenie pracy | Agent uruchamia rzeczywistą funkcję, zanim uzna zadanie za ukończone. | [Udowodnij, że działa](/principles/prove-it-works) |

Wiele playbooków i skilli wprost odsyła do zasad. Na przykład [Naprawa błędu](/playbooks/bug-fix) odwołuje się do dzielenia pracy na sprawdzalne części, a [Refaktoryzacja](/playbooks/refactoring) wymienia kilka zasad dotyczących porządkowania kodu. Zasady działają także wtedy, gdy dany krok ich nie wymienia: agent stosuje tę, której sytuacja pasuje do bieżącej decyzji.

## Odpowiedzialność za decyzje {#accountability}

W odpowiedzi agent wymienia każdą zasadę, która wpłynęła na decyzję, oraz konkretny wybór, który zmieniła. Może przywołać tylko te zasady, których szczegółowe pliki `SKILL.md` przeczytał w bieżącej sesji. Jeśli agent wymienia zasadę, ale nie wskazuje żadnej decyzji, oznacza to, że jej nie zastosował.

## Kierowanie pracą za pomocą nazw zasad {#steering}

Nie musisz osobno uruchamiać zasad. Wystarczy krótka uwaga w rozmowie:

```text
Zastosuj subtract before you add. Najpierw usuń nieaktualne adaptery, potem zaprojektuj resztę.
```

```text
Zastosuj prove it works. Uruchom prawdziwy import i pokaż zapisane rekordy.
```

Więcej przykładów znajdziesz w rozdziale oficjalnego przewodnika: [Korzystanie z zasad](/guide/08-principles).

## Katalog zasad {#catalog}

Kategorie odpowiadają podziałowi w `poteto-mode`.

### Podstawowe {#principles-core}

<CatalogGrid section="principles" category="core" />

### Architektura {#principles-architecture}

<CatalogGrid section="principles" category="architecture" />

### Weryfikacja {#principles-verification}

<CatalogGrid section="principles" category="verification" />

### Delegowanie {#principles-delegation}

<CatalogGrid section="principles" category="delegation" />

### Meta {#principles-meta}

<CatalogGrid section="principles" category="meta" />

## Powiązane strony {#related}

- [Playbooki](/playbooks/): 22 procesy pracy, w których agent stosuje te zasady.
- [Architektura](/structure/architecture): miejsce zasad w strukturze pstack.
