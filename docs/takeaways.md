---
title: "Podsumowanie"
description: "Podsumowanie"
---

# Podsumowanie

<GuideBox>

**Po co jest.** Łączy elementy pstack w jedno wyjaśnienie tego, dlaczego wtyczka ogranicza powstawanie niedbałego kodu.

**Kiedy użyć.** Po przeczytaniu wprowadzenia lub oficjalnego przewodnika, gdy chcesz ocenić, które rozwiązania przenieść do własnej pracy.

**Co daje w praktyce.** Otrzymujesz listę mechanizmów, które działają na kolejnych etapach pracy, oraz wskazówki, od czego zacząć we własnym projekcie.

</GuideBox>

## Każda warstwa odpowiada za inny rodzaj kontroli

[Architektura pstack](/structure/architecture) rozdziela wybór sposobu pracy, kolejność kroków, wykonanie konkretnych czynności i kryteria decyzji. Użytkownik podaje cel przez [`/poteto-mode`](/entry/poteto-mode). Playbook dostarcza kroki, o których użytkownik mógłby zapomnieć. Skille narzędziowe określają, jak wykonać dany krok, a zasady rozstrzygają, którą z możliwych decyzji wybrać.

## Przed napisaniem kodu: dowody i wybór projektu

- Przy naprawie błędu agent najpierw go odtwarza i szuka [przyczyny źródłowej](/principles/fix-root-causes). Nie poprawia pierwszego miejsca, które wygląda na podejrzane.
- Przed napisaniem logiki określa strukturę danych. Gdy zmiana przekracza granicę funkcji, `architect` ustala typy i granice modułów.
- Gdy nie wiadomo, który wariant jest lepszy, agent buduje prototypy lub porównuje kilka rozwiązań przez `arena`.

## Podczas pracy: małe zmiany i podział odpowiedzialności

Zasady preferują usuwanie kodu i najmniejszą zmianę rozwiązującą problem. Agent prowadzący deleguje pracę [subagentom](/agents/poteto-agent), ale sam przegląda diff i odpowiada za wynik. [Reguły dla subagentów](/agents/worker) przekazują im te same wymagania niezależnie od tego, kto je uruchomił.

Agent może samodzielnie podejmować odwracalne decyzje. Zatrzymuje się przed działaniami nieodwracalnymi, takimi jak wdrożenie, usunięcie danych czy wymuszone wypchnięcie zmian do współdzielonej gałęzi.

## Po zmianie: porządki i niezależna weryfikacja

Przed przeglądem kod jest czyszczony, a komentarze sprawdza [Comment Sicko](/agents/comment-sicko), który ich nie napisał. Weryfikacja odbywa się na prawdziwej aplikacji. Udane budowanie programu nie wystarcza. Przed scaleniem zmianę sprawdza inny agent niż ten, który ją napisał.

## Po wielu zadaniach: wnioski zapisane w repozytorium

Jeśli agent powtarza ten sam błąd, `/correct` zmienia architekturę, typy, reguły lintera lub testy. Dokumentacja jest ostatnim wyborem, ponieważ pominięcie zapisanej reguły nie powoduje automatycznego błędu. Dzięki temu kolejne zadania zaczynają się w środowisku, które lepiej zapobiega znanym pomyłkom.

## Od czego zacząć

1. Uruchom `/setup-pstack` i przygotuj skill weryfikacyjny dla swojego projektu, zgodnie z rozdziałem [Instalacja i konfiguracja](/guide/01-setup).
2. Wykonaj jedno małe, prawdziwe zadanie, podając cel i warunek zakończenia.
3. Sprawdź dowody przedstawione przez agenta.
4. Gdy ten sam błąd powtórzy się drugi raz, usuń jego przyczynę w repozytorium.
5. Dopiero potem zostawiaj agenta z [pracą bez nadzoru](/guide/07-overnight) lub uruchamiaj [automatyzację Benny](/benny/).
