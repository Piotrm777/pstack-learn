---
title: "Oficjalny przewodnik"
description: "Oficjalny przewodnik"
---

# Oficjalny przewodnik

<GuideBox>

**Po co jest.** Prowadzi przez pierwsze prawdziwe zadanie z pstack, od instalacji do pracy bez nadzoru.

**Kiedy użyć.** Gdy zaczynasz korzystać z pstack. Za pierwszym razem czytaj rozdziały po kolei, później możesz wracać do pojedynczych rozdziałów.

**Co daje w praktyce.** Uczysz się opisywać agentowi cel i sposób sprawdzenia wyniku, zamiast ręcznie wybierać każdy skill.

</GuideBox>

## Tłumaczenie

pstack działa najlepiej, gdy przestajesz szczegółowo kontrolować każdy ruch agenta. Opisujesz, czego chcesz i po czym poznasz, że praca jest skończona. `/poteto-mode` wybiera playbook, uruchamia pozostałe skille, gdy wymagają tego kroki, i pokazuje ci dowody. Ten przewodnik uczy tego nawyku na realistycznych promptach.

Oto czego się nauczysz:

1. [Instalacja i konfiguracja pstack](/guide/01-setup). Zainstaluj wtyczkę i wybierz modele.
2. [Kierowanie pracy przez `/poteto-mode`](/guide/02-poteto-mode). Podaj cel i zobacz, jak wybiera playbook.
3. [Rozumienie kodu](/guide/03-understand). Rozpoznanie bez wprowadzania zmian, a następnie `/how`, `/why`, `/teach` i `/recall`, zanim cokolwiek zmienisz.
4. [Projektowanie zmiany](/guide/04-design). `/architect`, `/arena`, `/swarm`, `/interrogate`, prototypy i plany, zanim kod utrwali określony kształt.
5. [Budowanie i porządkowanie zmiany](/guide/05-build-and-clean). Playbooki do budowania kodu, `/tdd`, `/unslop` i `/no-comments`.
6. [Weryfikacja i dostarczanie zmian](/guide/06-verify-and-ship). Udowodnij zachowanie w prawdziwej aplikacji, formalnie zweryfikuj to, do czego testy rzadko docierają, sprawdź liczby przez `/benchmark-checklist`, a następnie otwórz PR o wąskim zakresie i doprowadź go do scalenia.
7. [Praca podczas twojego snu](/guide/07-overnight). Zaufanie przed uruchamianiem pętli, ustalenia na czas nocnej pracy, dziennik decyzji, który możesz skontrolować, oraz projekty i automatyzacje wykraczające poza pracę jednego agenta.
8. [Kierowanie agentem za pomocą nazw zasad](/guide/08-principles). 24 nazwy, które zmieniają kierunek pracy agenta w trakcie zadania.
9. [Dostosowanie do siebie](/guide/09-make-it-yours). Twój własny tryb, `/correct` dla powtarzających się błędów i sposób testowania zmiany skilla.
10. [Przepisy i pułapki](/guide/10-recipes-and-pitfalls). Prompty do skopiowania i błędy, których należy unikać.

Za pierwszym razem czytaj strony po kolei. Później każdą stronę można czytać niezależnie.

Gdy utkniesz lub nie wiesz, który skill pasuje, wpisz [`/poteto-help`](/skills/poteto-help) wraz ze swoim pytaniem:

```text
/poteto-help which skill should i use to review this branch?
```

Odpowiada, daje ci prompt do wysłania i podaje odnośnik do skilla lub strony przewodnika, z których pochodzi odpowiedź. Nie rozpoczyna pracy, ponieważ uruchomienie pstack zużywa rzeczywiste tokeny, więc wysyłasz prompt, gdy jesteś gotowy. Działa tylko wtedy, gdy go wpiszesz.

### Jeśli zapamiętasz tylko jedną rzecz {#if-you-only-remember-one-thing}

Podaj agentowi własnymi słowami cel i sposób jego sprawdzenia:

```text
/poteto-mode the export writes duplicate rows when a retry lands mid-run. repro first, then fix and verify.
```

Nie musisz podawać nazwy playbooka ani wymieniać skilli. „repro first” i wynik, który da się sprawdzić, to wszystkie wskazówki, których `/poteto-mode` potrzebuje do pokierowania pracą. Dopasowuje playbook Bug fix, kopiuje kroki do listy zadań i wywołuje odpowiednie skille w miarę wykonywania kolejnych kroków.

Dalej: [Instalacja i konfiguracja pstack](/guide/01-setup).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/README.md</div>

<<< @/sources/docs/guide/README.md {md}

</details>
