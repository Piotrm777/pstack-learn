---
title: "Budowanie i porządkowanie kodu"
description: "Budowanie i porządkowanie kodu"
---

# Budowanie i porządkowanie kodu

<GuideBox>

**Po co jest.** Pokazuje, jak opisać typowe zadania programistyczne i jak oczyścić kod, tekst oraz komentarze przed przeglądem.

**Kiedy użyć.** Przy naprawie błędu, dodawaniu funkcji, refaktoryzacji, poprawie wydajności i przed każdym commitem.

**Co daje w praktyce.** W prompcie podajesz obserwacje i ograniczenia, a playbook dodaje wymagane kontrole. Do przeglądu trafia diff bez zbędnych komentarzy, nieuzasadnionych zabezpieczeń i zmian niezwiązanych z zadaniem.


**Dlaczego i jaki jest koszt.** Dlaczego czysty kod i reguły lintera zatrzymują slop lepiej niż dłuższe prompty wyjaśnia [Odwrócona piramida zaufania](/quality/trust-pyramid).

</GuideBox>

## Tłumaczenie

Playbooki do budowania kodu łączy jedna dyscyplina. Powiedz, co zaobserwowałeś, i pozwól playbookowi wymagać dowodów. Ta strona pokazuje, co umieścić w prompcie dla każdego typowego zadania budowania kodu, a następnie opisuje nawyk porządkowania, dzięki któremu diffy pozostają łatwe do przeglądu.

### W prompcie dla każdego playbooka podaj to, co wiesz {#prompt-each-build-playbook-with-what-you-know}

Prompt dotyczący błędu opisuje objaw i prosi najpierw o odtworzenie błędu:

```text
/poteto-mode this command emits two records after a retry. repro first, then fix and verify.
```

Prompt dotyczący nowej funkcji opisuje zachowanie i to, co nie może się zmienić:

```text
/poteto-mode add a --json flag. text output stays byte-identical. verify both forms.
```

Prompt dotyczący refaktoryzacji utrwala zachowanie przed zmianą struktury:

```text
/poteto-mode move parsing into one module, zero behavior change. record the current output first and prove it's unchanged after.
```

Prompt dotyczący wydajności podaje pomiar, a nie wrażenie:

```text
/poteto-mode startup takes 1.8s on this fixture. trace it, fix the measured cause, show me before and after.
```

Każdy z nich trafia do swojego playbooka ([Bug fix](/playbooks/bug-fix), [Feature](/playbooks/feature), [Refactoring](/playbooks/refactoring), [Perf issue](/playbooks/perf-issue)), a playbook dostarcza kroki, których nie wpisałeś: odtwórz błąd przed naprawą, określ strukturę danych przed implementacją, utrwal zachowanie przed przebudową, profiluj przed optymalizacją.

Do systematycznej poprawy jednej liczby służy [playbook Hillclimb](/playbooks/hillclimb). Podaj mu metrykę, cel i minimalną liczbę prób, a będzie sprawdzał po jednej hipotezie przy niezmiennym harnessie pomiarowym. Zachowuje poprawę i wycofuje wszystko inne.

Oba playbooki dotyczące wydajności sprawdzają swoje liczby przez [`/benchmark-checklist`](/skills/benchmark-checklist). Perf issue sprawdza pomiar bazowy i każdą kolejną liczbę, a Hillclimb sprawdza swój harness przed jego zamrożeniem. Rozdział [Weryfikacja i dostarczanie zmian](/guide/06-verify-and-ship#vet-a-measured-number-with-benchmark-checklist) pokazuje, kiedy wpisać to polecenie samodzielnie.

Czasami chcesz poznać przyczynę przed jakąkolwiek naprawą. Przy objawie występującym na żywo, takim jak wyciek, zużycie procesora w stanie bezczynności lub zakłócenie wizualne, [playbook Runtime forensics](/playbooks/runtime-forensics) dodaje instrumentację do działającego procesu. Przy już zapisanym profilu [playbook Trace forensics](/playbooks/trace-forensics) czyta zapisany materiał i przypisuje najbardziej obciążającą ramkę do kodu źródłowego. Oba zwracają diagnozę, a nie poprawkę:

```text
/poteto-mode here's a cpuprofile from the slow startup. tell me where the time goes and which source lines own it. no fix yet.
```

### Najpierw napisz test zakończony niepowodzeniem przez `/tdd` {#write-the-failing-test-first-with-tdd}

Gdy błąd można tanio przetestować lokalnie, cały prompt może składać się z dwóch słów:

```text
/tdd implement
```

W danym kontekście to wystarczy. [`/tdd`](/skills/tdd) pisze najmniejszy test, który kończy się niepowodzeniem z zamierzonego powodu, następnie poprawkę, a potem ponownie uruchamia test. Jeśli test wymagałby rozbudowanej konfiguracji harnessa lub kruchych atrap, skill informuje o tym i zamiast tego używa najbliższej kontroli, którą da się uruchomić. Nie wymuszaj testu tam, gdzie prawdziwe polecenie jest mocniejszym dowodem.

### Wczytaj reguły TypeScript po nazwie {#load-the-typescript-rules-by-name}

[`typescript-best-practices`](/skills/typescript-best-practices) zamienia zasady systemu typów w konkretne reguły: unie rozróżnialne, `unknown` na granicach, uwzględnianie wszystkich wariantów, typy wyprowadzone ze schematów. Nie wczytuje się samodzielnie, więc wpisz `/typescript-best-practices`, gdy zadanie dotyczy plików `.ts` lub `.tsx`.

### Posprzątaj przed commitem {#clean-before-you-commit}

[Playbook Opening a PR](/playbooks/opening-a-pr) uruchamia `/deslop` na diffie przed każdym commitem, a poteto-mode stosuje [`/unslop`](/skills/unslop) do opisu PR i treści opisów commitów. `/deslop` znajduje się we wtyczce `cursor-team-kit`, a nie w pstack. Jeśli go nie masz, poproś o ten sam rezultat prostymi słowami: usuń komentarze opisujące oczywiste działania, nieuzasadnione warunki zabezpieczające, martwe ścieżki zgodności i niepowiązane edycje.

W przypadku tekstu `/unslop` przyjmuje wskazanie tego, co poprawić, oraz wszelkie dodatkowe reguły:

```text
/unslop the readme changes, no emdashes
```

Wypracujesz własne skróty. Skill dobrze odczytuje intencję ze zwięzłych promptów takich jak `unslop that, tighten it`.

### Usuń komentarze przez `/no-comments` {#strip-the-comments-with-no-comments}

Komentarze wymagają osobnego przeglądu, i to nie przez agenta, który je napisał. Autor broni swoich komentarzy tak, jak ty broniłbyś swoich. Dlatego przed przeglądem przekaż je komuś, kto spojrzy na nie świeżym okiem:

```text
/no-comments the diff
```

[`/no-comments`](/skills/no-comments) uruchamia [Comment Sicko](/agents/comment-sicko), recenzenta tylko do odczytu z krótką listą komentarzy do zachowania: nagłówki licencyjne, komentarze dokumentacyjne publicznego API, odnośniki wyjaśniające to, czego nie może wyjaśnić kod, oraz zachowanie wymuszone przez zewnętrzną zależność, której nie możesz zmienić. Wszystko inne znika. Zaskoczenie we własnym kodzie nie otrzymuje takiego wyjątku. Komentarz wraca jako oznaczenie potrzeby refaktoryzacji, a `/no-comments` naprawia zaakceptowane oznaczenia, usuwając ich przyczynę źródłową. Gdy komentarz deklaruje ograniczenie, na przykład „do not remove”, skill proponuje zapisanie tego twierdzenia jako typu, testu lub reguły lintera. W obu przypadkach komentarz zostaje usunięty.

Warto pamiętać o podziale pracy. `/deslop` usuwa fuszerkę z kodu, `/unslop` usuwa ją z tekstu, a `/no-comments` przekazuje komentarze recenzentowi, który ich nie napisał.

**Pułapka:** porządki nie są opcjonalnym upiększaniem. Diff z komentarzami opisującymi oczywiste działania i zbędnym kodem defensywnym wygląda dla recenzentów na niedokończony, a w dodatkowym kodzie kryje się następny błąd. Jeśli diff wydaje się rozdęty, napisz `deslop it` przed commitem, a nie dopiero po uwadze z przeglądu.

Dalej: [Weryfikacja i dostarczanie zmian](/guide/06-verify-and-ship).

## Oryginał

<details class="source-doc">
<summary><span>Oryginał angielski — pstack 0.15.51</span><span class="source-doc__toggle" aria-hidden="true"></span></summary>

<div class="source-doc__path">docs/guide/05-build-and-clean.md</div>

<<< @/sources/docs/guide/05-build-and-clean.md {md}

</details>
