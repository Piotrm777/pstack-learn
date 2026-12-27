<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'

const props = defineProps<{ name: 'routing' | 'arena' | 'overnight' | 'architecture' | 'lifecycle' }>()
const { lang } = useData()
const en = computed(() => lang.value === 'en-US')

type Node = { x: number; y: number; w: number; h?: number; title: string; sub?: string; tone?: number }
type Edge = { noArrow?: boolean; d: string; label?: string; lx?: number; ly?: number }
type Diagram = { title: string; w: number; h: number; nodes: Node[]; edges: Edge[] }

const colors = ['#FFA533', '#FF4A6A', '#a046e1', '#3FA2EB', '#00C2B6']
const t = (pl: string, enText: string) => en.value ? enText : pl

function node(x: number, y: number, w: number, title: string, sub = '', tone = 3, h = 58): Node {
  return { x, y, w, h, title, sub, tone }
}
function down(x: number, y1: number, y2: number): Edge { return { d: 'M' + x + ' ' + y1 + ' V' + y2 } }

const wide = computed<Diagram>(() => {
  if (props.name === 'routing') {
    const routes = [
      [t('Pytanie bez zmian', 'Read-only question'), 'Investigation'],
      [t('Tylko struktura', 'Structure only'), 'Refactoring'],
      [t('Błąd', 'Defect'), 'Bug fix'],
      [t('Zmierzone spowolnienie', 'Measured slowness'), 'Perf issue'],
      [t('Nowe zachowanie', 'New behavior'), 'Feature'],
      [t('Duża lub inna praca', 'Large or unmatched work'), 'figure-it-out']
    ]
    const nodes: Node[] = [
      node(10, 16, 180, t('Twój prompt', 'Your prompt'), '', 0, 60),
      node(230, 16, 180, 'poteto-mode', '', 1, 60),
      node(450, 16, 180, t('Indeks zasad', 'Principles index'), t('czytany na początku', 'read at the start'), 2, 60),
    ]
    const edges: Edge[] = [
      { d: 'M190 46 H230' },
      { d: 'M410 46 H450' },
      { d: 'M540 76 V98 H22 V' + (122 + 2 * 84 + 31), noArrow: true },
      { d: 'M540 98 H618 V' + (122 + 2 * 84 + 31), noArrow: true }
    ]
    routes.forEach((r, i) => {
      const row = Math.floor(i / 2)
      const right = i % 2 === 1
      const x = right ? 344 : 44
      const y = 122 + row * 84
      const cy = y + 31
      nodes.push(node(x, y, 252, r[1], r[0], i === 5 ? 2 : 3, 62))
      if (!right) {
        edges.push({ d: 'M22 ' + cy + ' H44' })
        edges.push({ d: 'M296 ' + cy + ' H320', noArrow: true })
      } else {
        edges.push({ d: 'M618 ' + cy + ' H596' })
        edges.push({ d: 'M344 ' + cy + ' H320', noArrow: true })
      }
    })
    edges.push({ d: 'M320 153 V390' })
    nodes.push(node(190, 390, 260, t('Weryfikacja i raport', 'Verification and report'), '', 4, 56))
    return { title: t('Jak poteto-mode wybiera playbook', 'How poteto-mode chooses a playbook'), w: 640, h: 454, nodes, edges }
  }

  if (props.name === 'arena') {
    const nodes: Node[] = [
      node(70, 16, 220, t('Jedno zadanie', 'One task'), '', 0, 58),
      node(350, 16, 220, t('Zespół', 'Panel'), t('z konfiguracji', 'from configuration'), 1, 58)
    ]
    const edges: Edge[] = [
      { d: 'M290 45 H350' },
      { d: 'M460 74 V96', noArrow: true },
      { d: 'M108 96 H532', noArrow: true }
    ]
    for (let i = 0; i < 3; i++) {
      const x = 10 + i * 212
      const cx = x + 98
      const label = i === 2 ? 'N' : String(i + 1)
      nodes.push(node(x, 122, 196, t('Kandydat ', 'Candidate ') + label, t('osobny worktree', 'separate worktree'), 2, 62))
      edges.push(down(cx, 96, 122))
      edges.push({ d: 'M' + cx + ' 184 V208', noArrow: true })
    }
    edges.push({ d: 'M108 208 H532', noArrow: true })
    edges.push(down(320, 208, 232))
    nodes.push(node(190, 232, 260, t('Niezależny sędzia', 'Cross-judge'), t('model innego dostawcy', 'another model vendor'), 3, 62))
    edges.push({ d: 'M320 294 V318 H100 V342' })
    nodes.push(
      node(10, 342, 180, t('Wybór podstawy', 'Pick a base'), t('najlepszy kandydat', 'best candidate'), 3, 62),
      node(230, 342, 180, t('Najlepsze części', 'Best parts'), t('dodane do podstawy', 'grafted into the base'), 3, 62),
      node(450, 342, 180, t('Weryfikacja', 'Verification'), t('sprawdzenie wyniku', 'check the result'), 4, 62)
    )
    edges.push({ d: 'M190 373 H230' }, { d: 'M410 373 H450' })
    return { title: t('Przebieg pracy /arena', '/arena workflow'), w: 640, h: 412, nodes, edges }
  }

  if (props.name === 'overnight') {
    const nodes: Node[] = [
      node(54, 18, 250, t('1. Sprawdź cel', '1. Check the goal'), t('warunek zakończenia', 'finish condition'), 0, 62),
      node(366, 18, 250, t('2. Najmniejsza zmiana', '2. Smallest change'), t('uzasadniona dowodami', 'justified by evidence'), 1, 62),
      node(54, 126, 250, t('5. Zapisz decyzję', '5. Log one decision'), t('jeden wiersz dziennika', 'one log row'), 3, 62),
      node(366, 126, 250, t('3. Zweryfikuj', '3. Verify'), t('na rzeczywistym artefakcie', 'against the real artifact'), 2, 62),
      node(366, 234, 250, t('4. Postęp?', '4. Progress?'), '', 3, 56),
      node(54, 340, 250, t('Tak: commit', 'Yes: commit'), t('zachowaj zmianę', 'keep the change'), 4, 62),
      node(366, 340, 250, t('Nie: odrzuć', 'No: discard'), t('usuń nieskuteczną zmianę', 'remove the ineffective change'), 1, 62)
    ]
    const edges: Edge[] = [
      { d: 'M304 49 H366' },
      down(491, 80, 126),
      down(491, 188, 234),
      { d: 'M491 290 V340' },
      { d: 'M491 314 H179 V340' },
      { d: 'M179 402 V426', noArrow: true },
      { d: 'M491 402 V426 H22 V157 H54' },
      { d: 'M179 126 V80' }
    ]
    return { title: t('Pętla pracy bez nadzoru', 'Unattended work loop'), w: 640, h: 438, nodes, edges }
  }

  if (props.name === 'architecture') {
    const layers = [
      {
        name: t('1. Wejście', '1. Entry'),
        items: [
          ['/poteto-mode', t('wybiera playbook', 'chooses a playbook')],
          ['/setup-pstack', t('ustawia modele i budżet', 'sets models and budget')],
          ['/poteto-help', t('pomaga wybrać skill', 'helps choose a skill')]
        ]
      },
      {
        name: t('2. Playbooki', '2. Playbooks'),
        items: [
          ['Bug fix', t('odtwórz, znajdź przyczynę,|napraw', 'reproduce, find cause, fix')],
          ['Feature', t('określ dane, zbuduj,|zweryfikuj', 'define data, build, verify')],
          ['Shipping', t('niezależna weryfikacja|i scalenie', 'independent verification|and merge')]
        ]
      },
      {
        name: t('3. Skille narzędziowe', '3. Tool skills'),
        items: [
          ['how · why · teach', t('rozumienie kodu', 'understanding code')],
          ['architect · arena', t('projektowanie i porównanie', 'design and comparison')],
          ['tdd · no-comments', t('testy i porządkowanie', 'tests and cleanup')]
        ]
      },
      {
        name: t('4. Zasady', '4. Principles'),
        items: [
          ['Fix Root Causes', t('napraw pierwsze|błędne miejsce', 'fix where it first|went wrong')],
          ['Prove It Works', t('sprawdź rzeczywisty|artefakt', 'check the real artifact')],
          ['Guard the Context|Window', t('duże zadania przekazuj|subagentom', 'delegate bulk work|to subagents')]
        ]
      }
    ]
    const nodes: Node[] = []
    const edges: Edge[] = []
    layers.forEach((l, i) => {
      const y = 16 + i * 154
      nodes.push(node(10, y, 620, l.name, '', i, 36))
      l.items.forEach((it, j) => nodes.push(node(10 + j * 212, y + 44, 196, it[0], it[1], i, 82)))
      if (i < 3) edges.push(down(320, y + 126, y + 154))
    })
    return { title: t('Cztery warstwy pstack', 'The four layers of pstack'), w: 640, h: 612, nodes, edges }
  }

  const steps = lifecycle()
  const details = [
    t('użytkownik wybiera /poteto-mode', 'user selects /poteto-mode'),
    t('określ cel i przeczytaj zasady', 'define goal, read principles'),
    t('Bug fix → lista zadań', 'Bug fix → todo list'),
    t('odtwórz błąd w interfejsie', 'reproduce in the real interface'),
    t('dowody z działania programu · why', 'runtime evidence · why'),
    t('zakres poprawki · architect', 'scope of the fix · architect'),
    t('implementacja przez poteto-agent', 'implementation by poteto-agent'),
    t('ten sam przypadek · Prove It Works', 'same case · Prove It Works'),
    t('tdd · /deslop · no-comments', 'tdd · /deslop · no-comments'),
    t('Opening a PR → raport', 'Opening a PR → report')
  ]
  const nodes: Node[] = []
  const edges: Edge[] = []
  steps.forEach((s, i) => {
    const row = Math.floor(i / 2)
    const right = row % 2 === 1 ? i % 2 === 0 : i % 2 === 1
    const x = right ? 350 : 10
    const y = 16 + row * 94
    nodes.push(node(x, y, 280, (i + 1) + '. ' + s[0], details[i], i < 2 ? 0 : i < 5 ? 1 : i < 7 ? 2 : i < 9 ? 3 : 4, 64))
    if (i < 9) {
      if (i % 2 === 0) {
        edges.push({ d: right ? 'M350 ' + (y + 32) + ' H290' : 'M290 ' + (y + 32) + ' H350' })
      } else {
        edges.push(down(x + 140, y + 64, y + 94))
      }
    }
  })
  return { title: t('Przebieg naprawy błędu w dziesięciu krokach', 'Bug fix lifecycle in ten steps'), w: 640, h: 464, nodes, edges }
})

function lifecycle(): string[][] {
  return [
    [t('Start', 'Start'), '/poteto-mode'],
    [t('Cel i zasady', 'Goal and rules'), t('indeks zasad', 'principles index')],
    [t('Playbook', 'Playbook'), t('lista zadań', 'todo list')],
    [t('Odtworzenie', 'Reproduction'), t('prawdziwy interfejs', 'real interface')],
    [t('Przyczyna', 'Cause'), 'why'],
    [t('Projekt', 'Design'), 'architect'],
    [t('Delegowanie', 'Delegation'), 'poteto-agent'],
    [t('Weryfikacja', 'Verification'), t('ten sam przypadek', 'same case')],
    [t('Porządki', 'Cleanup'), 'tdd · no-comments'],
    [t('PR i raport', 'PR and report'), 'Opening a PR']
  ]
}

// Narrow layout: every diagram becomes a vertical sequence with labeled branches.
const narrow = computed<Diagram>(() => {
  let items: { title: string; sub?: string; tone?: number }[] = []
  if (props.name === 'routing') {
    items = [
      { title: t('Twój prompt', 'Your prompt'), tone: 0 },
      { title: 'poteto-mode', sub: t('czyta indeks zasad', 'reads the principles index'), tone: 1 },
      { title: 'Investigation', sub: t('pytanie bez zmian', 'read-only question'), tone: 3 },
      { title: 'Bug fix', sub: t('błąd', 'defect'), tone: 3 },
      { title: 'Feature', sub: t('nowe zachowanie', 'new behavior'), tone: 3 },
      { title: 'Refactoring', sub: t('tylko struktura', 'structure only'), tone: 3 },
      { title: 'Perf issue', sub: t('zmierzone spowolnienie', 'measured slowness'), tone: 3 },
      { title: 'figure-it-out', sub: t('duża lub inna praca', 'large or unmatched work'), tone: 2 },
      { title: t('Weryfikacja i raport', 'Verification and report'), tone: 4 }
    ]
  } else if (props.name === 'arena') {
    items = [
      { title: t('Jedno zadanie', 'One task'), tone: 0 },
      { title: t('Skonfigurowany zespół', 'Configured panel'), tone: 1 },
      { title: t('Kandydaci 1, 2, … N', 'Candidates 1, 2, … N'), sub: t('praca równoległa w osobnych miejscach', 'parallel work in separate locations'), tone: 2 },
      { title: t('Niezależny sędzia', 'Cross-judge'), sub: t('model innego dostawcy', 'another model vendor'), tone: 3 },
      { title: t('Wybór podstawy', 'Pick a base'), tone: 3 },
      { title: t('Przeniesienie najlepszych części', 'Graft the best parts'), tone: 3 },
      { title: t('Weryfikacja', 'Verification'), tone: 4 }
    ]
  } else if (props.name === 'overnight') {
    items = [
      { title: t('1. Sprawdź warunek zakończenia', '1. Check the finish condition'), tone: 0 },
      { title: t('2. Najmniejsza uzasadniona zmiana', '2. Smallest justified change'), tone: 1 },
      { title: t('3. Zweryfikuj', '3. Verify'), sub: t('na rzeczywistym artefakcie', 'against the real artifact'), tone: 2 },
      { title: t('4. Postęp?', '4. Progress?'), sub: t('tak: commit · nie: odrzuć', 'yes: commit · no: discard'), tone: 3 },
      { title: t('5. Zapisz decyzję', '5. Log one decision'), sub: t('wróć do kroku 1', 'return to step 1'), tone: 4 }
    ]
  } else if (props.name === 'architecture') {
    const w = wide.value.nodes
    for (let i = 0; i < 4; i++) {
      const group = w.slice(i * 4, i * 4 + 4)
      items.push({ title: group[0].title, sub: group.slice(1).map(n => n.title.replace('|', ' ')).join('|'), tone: i })
    }
    } else {
    items = lifecycle().map((s, i) => ({ title: (i + 1) + '. ' + s[0], sub: s[1], tone: i < 2 ? 0 : i < 5 ? 1 : i < 7 ? 2 : i < 9 ? 3 : 4 }))
  }

  const nodes: Node[] = []
  const edges: Edge[] = []
  let y = 8
  items.forEach((it, i) => {
    const count = 1 + (it.sub ? it.sub.split('|').length : 0)
    const h = count > 2 ? 24 + count * 20 : 54
    nodes.push(node(8, y, 304, it.title, it.sub || '', it.tone ?? 3, h))
    if (i < items.length - 1) edges.push(down(160, y + h, y + h + 24))
    y += h + 24
  })
  return { title: wide.value.title, w: 320, h: y - 16, nodes, edges }
})

const variants = computed(() => [
  { key: 'wide', d: wide.value },
  { key: 'narrow', d: narrow.value }
])
function textLines(n: Node, narrowView: boolean) {
  const titleSize = narrowView ? 16 : 19
  const subSize = narrowView ? 14 : 17
  const all = [
    ...n.title.split('|').map(text => ({ text, cls: 'flow-title', size: titleSize })),
    ...(n.sub ? n.sub.split('|').map(text => ({ text, cls: 'flow-sub', size: subSize })) : [])
  ]
  const total = all.reduce((sum, l) => sum + l.size, 0)
  let y = n.y + (n.h || 58) / 2 - total / 2
  return all.map(l => {
    y += l.size
    return { ...l, y: y - 4 }
  })
}
const uid = computed(() => 'flow-' + props.name)
</script>

<template>
  <figure class="flow-diagram">
    <svg
      v-for="v in variants"
      :key="v.key"
      :class="'flow-diagram__' + v.key"
      :viewBox="'0 0 ' + v.d.w + ' ' + v.d.h"
      role="img"
      :aria-label="v.d.title"
      xmlns="http://www.w3.org/2000/svg"
    >
      <defs>
        <linearGradient :id="uid + v.key + '-grad'" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0%" stop-color="#ef5909" />
          <stop offset="33.333%" stop-color="#d70e44" />
          <stop offset="66.666%" stop-color="#a046e1" />
          <stop offset="100%" stop-color="#1676c3" />
        </linearGradient>
        <marker :id="uid + v.key + '-arrow'" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
          <path d="M0 0 L10 5 L0 10 Z" fill="#AEAEAE" />
        </marker>
      </defs>
      <rect x="0" y="0" :width="v.d.w" height="3" :fill="'url(#' + uid + v.key + '-grad)'" />
      <path
        v-for="(e, i) in v.d.edges"
        :key="'e' + i"
        :d="e.d"
        fill="none"
        stroke="#AEAEAE"
        stroke-width="1.6"
        :marker-end="e.noArrow ? undefined : 'url(#' + uid + v.key + '-arrow)'"
      />
      <g v-for="(n, i) in v.d.nodes" :key="'n' + i">
        <rect :x="n.x" :y="n.y" :width="n.w" :height="n.h || 58" rx="12" fill="#282828" :stroke="colors[n.tone || 0]" stroke-opacity=".75" />
        <text
          v-for="(l, j) in textLines(n, v.key === 'narrow')"
          :key="j"
          :x="n.x + n.w / 2"
          :y="l.y"
          text-anchor="middle"
          :class="l.cls"
        >{{ l.text }}</text>
      </g>
    </svg>
    <figcaption>{{ wide.title }}</figcaption>
  </figure>
</template>

<style scoped>
.flow-diagram {
  margin: 24px 0;
  padding: 18px;
  background: #141414;
  border: 1px solid #282828;
  border-radius: 20px;
}
.flow-diagram svg { display: block; width: 100%; height: auto; }
.flow-diagram__narrow { display: none !important; }
.flow-title { fill: #FDFDFD; font-size: 16px; font-weight: 600; }
.flow-sub { fill: #DFDFDF; font-size: 14px; }
figcaption { margin-top: 12px; color: #AEAEAE; font-size: 13px; text-align: center; }
@media (max-width: 700px) {
  .flow-diagram { padding: 10px; }
  .flow-diagram__wide { display: none !important; }
  .flow-diagram__narrow { display: block !important; }
  .flow-title { font-size: 14px; }
  .flow-sub { font-size: 12px; }
}
</style>
