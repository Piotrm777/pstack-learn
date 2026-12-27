@@pl-guide
**Po co jest ten skill.** Pozwala ustalić strukturę rozwiązania, zanim powstanie kod. Agent porównuje dwa różne projekty i uczestniczy w implementacji wybranego rozwiązania.

**Kiedy go użyć.** Przed nietrywialną pracą, w której zbyt wczesne pisanie kodu mogłoby utrwalić niewłaściwy podział systemu. Wywołaj go poleceniem `/architect` albo poproś: „Zaprojektuj to”.

**Co daje w praktyce.** Otrzymujesz projekt, w którym każdy element stanu ma jednego właściciela, każde zadanie wykonuje się w jeden sposób, a kod korzystający z modułów musi wiedzieć o nich jak najmniej.

@@en-guide
**Purpose.** Settles the structure of a solution before any code is written. The agent compares two different designs and stays involved during implementation.

**When to use it.** Before non-trivial work where writing code too early could lock in the wrong structure. Invoke it with `/architect` or ask the agent to design something.

**What it gives you.** A design in which each piece of state has one owner, each task has one way of being done, and callers need to know as little as possible about the modules they use.

@@pl
**Opis:** Naszkicuj typy, sygnatury i strukturę modułów przed napisaniem kodu, a następnie nadal uczestnicz w pracy, gdy implementacja uzupełnia ten projekt. Używaj dla `/architect`, poleceń „zaprojektuj architekturę tego”, „zaprojektuj to” lub nietrywialnej pracy, w której natychmiastowe przejście do kodu utrwaliłoby niewłaściwą strukturę.

Przed napisaniem kodu prześledź każdy system, którego dotyczy zmiana, a następnie naszkicuj dwie różne postacie rozwiązania (typy, sygnatury, granice modułów) i wybierz tę, w której każdy element stanu ma jednego właściciela, każde zadanie ma jeden sposób wykonania, a kod wywołujący musi wiedzieć najmniej. Jeśli obejścia problemu się powtarzają, zaprojektuj rozwiązanie od nowa zamiast je łatać.

W przypadku dużego lub spornego projektu uruchom skill **arena** zamiast samodzielnie szkicować rozwiązanie.

@@pl-after
Zobacz też: [arena](site:skills/arena), [Przemyśl projekt od nowa](site:principles/redesign-from-first-principles).
@@en-after
See also: [arena](site:skills/arena), [Redesign from first principles](site:principles/redesign-from-first-principles).
