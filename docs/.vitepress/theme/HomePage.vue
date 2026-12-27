<script setup lang="ts">
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'
import ArchitectureDiagram from './ArchitectureDiagram.vue'

const { lang } = useData()
const en = computed(() => lang.value === 'en-US')
const link = (p: string) => withBase((en.value ? '/en' : '') + p)

const t = computed(() => en.value ? {
  badge: 'Unofficial guide · pstack 0.15.51',
  h1a: 'Learn how pstack ',
  h1b: 'organizes an agent’s work',
  lead: 'pstack is a collection of instructions for coding agents. See how an agent chooses a workflow, delegates tasks, and proves that its changes work.',
  primary: 'Start with the introduction',
  secondary: 'See the architecture',
  stats: [
    ['22', 'Playbooks', '/playbooks/'],
    ['24', 'Principles', '/principles/'],
    ['35', 'Tool skills', '/skills/'],
    ['10', 'Guide chapters', '/guide/']
  ],
  archEyebrow: 'How it fits together',
  archTitle: 'Four layers, ',
  archAccent: 'one consistent workflow',
  archLead: 'The agent starts in poteto-mode, follows the playbook for the task, and uses specialized skills. Engineering principles guide its decisions at every stage.',
  archLink: 'Read about the architecture',
  cycleLink: 'See the task lifecycle',
  readEyebrow: 'Suggested reading',
  readTitle: 'See how an article is structured',
  readLead: 'Each article starts with a short explanation, followed by the complete documentation.',
  samples: [
    { tag: 'Playbook', title: 'Bug fix', text: 'Six steps from reproducing a bug to opening a pull request, with evidence required for every change.', to: '/playbooks/bug-fix' },
    { tag: 'Principle', title: 'Fix Root Causes', text: 'Find the first place where the system went wrong and correct it there, instead of hiding the symptom.', to: '/principles/fix-root-causes' },
    { tag: 'Tool skill', title: 'architect', text: 'Compare two designs before writing code and choose the one with clear ownership and simple boundaries.', to: '/skills/architect' }
  ],
  more: 'Read article',
  secEyebrow: 'Contents',
  secTitle: 'Explore the guide',
  secLead: 'The complete guide to pstack 0.15.51, in Polish and English. Start with the introduction or go straight to the section you need.',
  sections: [
    { title: 'Introduction', text: 'What pstack is, how to read this guide, and where to begin.', tag: '2 articles', to: '/intro/what-is-pstack' },
    { title: 'Code Quality', text: 'What problem do you want to solve? Paths from a daily coding symptom to a deterministic CI gate and the right playbook.', tag: '7 articles', to: '/quality/' },
    { title: 'Architecture', text: 'The file structure, four layers, task lifecycle, entry points, and agents.', tag: 'Architecture', to: '/structure/architecture' },
    { title: 'Playbooks', text: 'Step-by-step workflows for features, bug fixes, refactoring, reviews, and shipping.', tag: '22 playbooks', to: '/playbooks/' },
    { title: 'Principles', text: 'Short engineering rules that agents cite when explaining their decisions.', tag: '24 principles', to: '/principles/' },
    { title: 'Tool skills', text: 'Specialized skills for understanding code, designing changes, verifying results, and writing.', tag: '35 skills', to: '/skills/' },
    { title: 'Official guide', text: 'Ten chapters, from setup to adapting pstack to your own work.', tag: '10 chapters', to: '/guide/' },
    { title: 'Benny automation', text: 'Automating the triage and fixing of issues reported in Slack.', tag: 'Automation', to: '/benny/' },
    { title: 'Takeaways', text: 'The main lessons from pstack and how to apply them in your own project.', tag: 'Summary', to: '/takeaways' }
  ],
  endTitle: 'Put pstack to work',
  endText: 'Follow the official guide from setup to your first task. Use the PL / EN switch in the top bar to open the same article in the other language.',
  endLink: 'Open the official guide',
  endSecondary: 'Read the takeaways'
} : {
  badge: 'Nieoficjalny przewodnik · pstack 0.15.51',
  h1a: 'Poznaj pstack i zobacz, ',
  h1b: 'jak pracuje agent',
  lead: 'pstack to zbiór instrukcji dla agentów programistycznych. Sprawdź, jak agent wybiera sposób pracy, deleguje zadania i udowadnia, że wprowadzone zmiany działają.',
  primary: 'Zacznij od wprowadzenia',
  secondary: 'Zobacz architekturę',
  stats: [
    ['22', 'Playbooki', '/playbooks/'],
    ['24', 'Zasady', '/principles/'],
    ['35', 'Skille narzędziowe', '/skills/'],
    ['10', 'Rozdziałów przewodnika', '/guide/']
  ],
  archEyebrow: 'Jak to działa',
  archTitle: 'Cztery warstwy, ',
  archAccent: 'jeden spójny sposób pracy',
  archLead: 'Agent zaczyna od poteto-mode, wykonuje playbook odpowiedni do zadania i korzysta ze specjalistycznych skilli. Na każdym etapie kieruje się zasadami inżynierii oprogramowania.',
  archLink: 'Przeczytaj o architekturze',
  cycleLink: 'Zobacz przebieg zadania',
  readEyebrow: 'Proponowane artykuły',
  readTitle: 'Zobacz, jak zbudowany jest artykuł',
  readLead: 'Każdy artykuł zaczyna się od krótkiego omówienia. Po nim znajdziesz pełne tłumaczenie i angielski oryginał.',
  samples: [
    { tag: 'Playbook', title: 'Naprawa błędu', text: 'Sześć kroków od odtworzenia błędu do otwarcia pull requesta. Każda zmiana musi mieć potwierdzenie w działaniu programu.', to: '/playbooks/bug-fix' },
    { tag: 'Zasada', title: 'Usuwaj przyczyny problemów', text: 'Znajdź pierwsze miejsce, w którym system zadziałał nieprawidłowo, i popraw je zamiast ukrywać objaw.', to: '/principles/fix-root-causes' },
    { tag: 'Skill narzędziowy', title: 'architect', text: 'Porównaj dwa projekty przed napisaniem kodu i wybierz ten z jasno określoną odpowiedzialnością i prostymi granicami.', to: '/skills/architect' }
  ],
  more: 'Czytaj artykuł',
  secEyebrow: 'Zawartość',
  secTitle: 'Zawartość przewodnika',
  secLead: 'Pełny przewodnik po pstack 0.15.51 po polsku i angielsku. Zacznij od wprowadzenia lub przejdź od razu do potrzebnej części.',
  sections: [
    { title: 'Wprowadzenie', text: 'Czym jest pstack, jak czytać ten przewodnik i od czego zacząć.', tag: '2 artykuły', to: '/intro/what-is-pstack' },
    { title: 'Inżynieria jakości', text: 'Jaki problem chcesz rozwiązać? Ścieżki od objawu w kodzie do deterministycznej kontroli CI i właściwego playbooka.', tag: '7 artykułów', to: '/quality/' },
    { title: 'Architektura', text: 'Struktura plików, cztery warstwy, przebieg zadania, punkty wejścia i agenci.', tag: 'Architektura', to: '/structure/architecture' },
    { title: 'Playbooki', text: 'Procesy krok po kroku: nowe funkcje, naprawa błędów, refaktoryzacja, przeglądy i wdrażanie zmian.', tag: '22 playbooki', to: '/playbooks/' },
    { title: 'Zasady', text: 'Krótkie reguły inżynieryjne, na które agenci powołują się przy wyjaśnianiu swoich decyzji.', tag: '24 zasady', to: '/principles/' },
    { title: 'Skille narzędziowe', text: 'Specjalistyczne skille do rozumienia kodu, projektowania zmian, weryfikacji wyników i pisania tekstów.', tag: '35 skilli', to: '/skills/' },
    { title: 'Oficjalny przewodnik', text: 'Dziesięć rozdziałów, od instalacji do dostosowania pstack do własnej pracy.', tag: '10 rozdziałów', to: '/guide/' },
    { title: 'Automatyzacja Benny', text: 'Automatyczna klasyfikacja i naprawa problemów zgłaszanych w Slacku.', tag: 'Automatyzacja', to: '/benny/' },
    { title: 'Podsumowanie', text: 'Najważniejsze wnioski z pstack i sposób ich zastosowania we własnym projekcie.', tag: 'Wnioski', to: '/takeaways' }
  ],
  endTitle: 'Zacznij pracę z pstack',
  endText: 'Przejdź przez oficjalny przewodnik od konfiguracji do pierwszego zadania. Przełącznik PL / EN na górnym pasku otwiera ten sam artykuł w drugim języku.',
  endLink: 'Otwórz oficjalny przewodnik',
  endSecondary: 'Przeczytaj podsumowanie'
})
</script>
<template>
  <div class="home">
    <section class="hero">
      <div class="wrap hero__inner">
        <span class="hero__badge"><span class="hero__dot"></span>{{ t.badge }}</span>
        <h1>{{ t.h1a }}<span class="gradient-text">{{ t.h1b }}</span></h1>
        <p class="hero__lead">{{ t.lead }}</p>
        <div class="hero__actions">
          <a class="pill pill--primary" :href="link('/intro/what-is-pstack')">{{ t.primary }} <span aria-hidden="true">→</span></a>
          <a class="pill pill--secondary" :href="link('/structure/architecture')">{{ t.secondary }}</a>
        </div>
        <dl class="stats">
          <a v-for="s in t.stats" :key="s[1]" class="stats__card stats__link" :href="link(s[2])">
            <dt>{{ s[1] }}</dt>
            <dd>{{ s[0] }}</dd>
          </a>
        </dl>
      </div>
    </section>

    <section id="architecture" class="section section--dark">
      <div class="wrap">
        <div class="section__head">
          <span class="eyebrow">{{ t.archEyebrow }}</span>
          <h2>{{ t.archTitle }}<span class="gradient-text">{{ t.archAccent }}</span></h2>
          <p>{{ t.archLead }}</p>
        </div>
        <ArchitectureDiagram />
        <div class="arch-actions">
          <a class="pill pill--primary" :href="link('/structure/architecture')">{{ t.archLink }} <span aria-hidden="true">→</span></a>
          <a class="pill pill--secondary" :href="link('/structure/lifecycle')">{{ t.cycleLink }}</a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="section__head">
          <span class="eyebrow">{{ t.readEyebrow }}</span>
          <h2>{{ t.readTitle }}</h2>
          <p>{{ t.readLead }}</p>
        </div>
        <div class="grid grid--three">
          <a v-for="s in t.samples" :key="s.to" class="card card--link" :href="link(s.to)">
            <span class="tag">{{ s.tag }}</span>
            <h3>{{ s.title }}</h3>
            <p>{{ s.text }}</p>
            <span class="card__more">{{ t.more }} <span aria-hidden="true">→</span></span>
          </a>
        </div>
      </div>
    </section>

    <section class="section section--white">
      <div class="wrap">
        <div class="section__head">
          <span class="eyebrow">{{ t.secEyebrow }}</span>
          <h2>{{ t.secTitle }}</h2>
          <p>{{ t.secLead }}</p>
        </div>
        <div class="grid grid--three">
          <a v-for="(s, i) in t.sections" :key="s.title" class="card card--link" :href="link(s.to)">
            <div class="card__top">
              <span class="card__num">0{{ i + 1 }}</span>
              <span class="tag tag--available">{{ s.tag }}</span>
            </div>
            <h3>{{ s.title }}</h3>
            <p>{{ s.text }}</p>
          </a>
        </div>
      </div>
    </section>

    <section class="section">
      <div class="wrap">
        <div class="closing">
          <div>
            <h2>{{ t.endTitle }}</h2>
            <p>{{ t.endText }}</p>
          </div>
          <div class="closing-actions">
            <a class="pill pill--primary" :href="link('/guide/')">{{ t.endLink }} <span aria-hidden="true">→</span></a>
            <a class="pill pill--secondary" :href="link('/takeaways')">{{ t.endSecondary }}</a>
          </div>
        </div>
      </div>
    </section>
  </div>
</template>

<style scoped>
.stats__link { display: flex; color: inherit; text-decoration: none; transition: transform .2s ease, border-color .2s ease, background-color .2s ease; }
.stats__link:hover, .stats__link:focus-visible { transform: translateY(-3px); border-color: #3FA2EB; }
.arch-actions, .closing-actions { display: flex; flex-wrap: wrap; gap: 12px; }
.arch-actions { justify-content: center; margin-top: 28px; }
.closing-actions { align-items: center; }
@media (prefers-reduced-motion: reduce) { .stats__link { transition: none; } }
</style>
