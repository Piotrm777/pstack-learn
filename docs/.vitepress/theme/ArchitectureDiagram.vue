<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'

const { lang } = useData()
const en = computed(() => lang.value === 'en-US')
const layers = computed(() => en.value
  ? [
      { title: 'Entry', lines: ['Receives the task', 'and selects a workflow'], example: '/poteto-mode' },
      { title: 'Playbooks', lines: ['Set out the steps', 'for each type of task'], example: 'bug-fix, feature' },
      { title: 'Tool Skills', lines: ['Carry out specific', 'parts of the work'], example: 'why, architect, tdd' },
      { title: 'Principles', lines: ['Guide decisions', 'throughout the task'], example: 'fix-root-causes' }
    ]
  : [
      { title: 'Wejście', lines: ['Przyjmuje zadanie', 'i wybiera sposób pracy'], example: '/poteto-mode' },
      { title: 'Playbooki', lines: ['Określają kolejne kroki', 'dla danego rodzaju zadań'], example: 'bug-fix, feature' },
      { title: 'Skille narzędziowe', lines: ['Wykonują konkretne', 'części pracy'], example: 'why, architect, tdd' },
      { title: 'Zasady', lines: ['Kierują decyzjami', 'w trakcie całego zadania'], example: 'fix-root-causes' }
    ])
const mobileLines = computed(() => en.value
  ? ['Receives the task and selects a workflow', 'Sets out the steps for each task', 'Carry out specific parts of the work', 'Guide decisions throughout the task']
  : ['Przyjmuje zadanie i wybiera proces', 'Określają kroki dla danego zadania', 'Wykonują konkretne części pracy', 'Kierują decyzjami w całym zadaniu'])
</script>

<template>
  <figure class="architecture">
    <svg class="architecture__wide" viewBox="0 0 1120 250" role="img" aria-labelledby="arch-wide-title arch-wide-desc">
      <title id="arch-wide-title">{{ en ? 'Four-layer architecture of pstack' : 'Cztery warstwy architektury pstack' }}</title>
      <desc id="arch-wide-desc">{{ layers.map(l => l.title).join(' → ') }}</desc>
      <defs>
        <linearGradient id="arch-grad-wide" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stop-color="#ef5909" />
          <stop offset=".33333" stop-color="#d70e44" />
          <stop offset=".66666" stop-color="#a046e1" />
          <stop offset="1" stop-color="#1676c3" />
        </linearGradient>
        <marker id="arch-arrow-wide" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="#DFDFDF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" />
        </marker>
      </defs>
      <g v-for="(l, i) in layers" :key="l.title" :transform="'translate(' + (i * 290) + ', 8)'">
        <rect x="1" y="1" width="246" height="232" rx="20" fill="#141414" stroke="#484848" />
        <rect x="24" y="24" width="44" height="5" rx="2.5" fill="url(#arch-grad-wide)" />
        <text x="224" y="36" text-anchor="end" class="arch-num">0{{ i + 1 }}</text>
        <text x="24" y="78" class="arch-title">{{ l.title }}</text>
        <text x="24" y="116" class="arch-text">{{ l.lines[0] }}</text>
        <text x="24" y="140" class="arch-text">{{ l.lines[1] }}</text>
        <rect x="24" y="172" width="200" height="36" rx="18" fill="#282828" />
        <text x="124" y="195" text-anchor="middle" class="arch-code">{{ l.example }}</text>
      </g>
      <path v-for="i in 3" :key="i" :d="'M ' + (i * 290 - 36) + ' 124 H ' + (i * 290 - 8)" stroke="#DFDFDF" stroke-width="1.6" fill="none" marker-end="url(#arch-arrow-wide)" />
    </svg>

    <svg class="architecture__narrow" viewBox="0 0 340 526" role="img" aria-labelledby="arch-narrow-title arch-narrow-desc">
      <title id="arch-narrow-title">{{ en ? 'Four-layer architecture of pstack' : 'Cztery warstwy architektury pstack' }}</title>
      <desc id="arch-narrow-desc">{{ layers.map(l => l.title).join(' → ') }}</desc>
      <defs>
        <linearGradient id="arch-grad-narrow" x1="0" x2="1" y1="0" y2="0">
          <stop offset="0" stop-color="#ef5909" />
          <stop offset=".33333" stop-color="#d70e44" />
          <stop offset=".66666" stop-color="#a046e1" />
          <stop offset="1" stop-color="#1676c3" />
        </linearGradient>
        <marker id="arch-arrow-narrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
          <path d="M 1 1 L 9 5 L 1 9" fill="none" stroke="#DFDFDF" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round" />
        </marker>
      </defs>
      <g v-for="(l, i) in layers" :key="l.title" :transform="'translate(1, ' + (1 + i * 136) + ')'">
        <rect x="0" y="0" width="338" height="112" rx="18" fill="#141414" stroke="#484848" />
        <rect x="18" y="20" width="5" height="72" rx="2.5" fill="url(#arch-grad-narrow)" />
        <text x="38" y="34" class="arch-title">{{ l.title }}</text>
        <text x="38" y="61" class="arch-text">{{ mobileLines[i] }}</text>
        <text x="38" y="89" class="arch-code">{{ l.example }}</text>
      </g>
      <path v-for="i in 3" :key="i" :d="'M 170 ' + (i * 136 - 19) + ' V ' + (i * 136 - 4)" stroke="#DFDFDF" stroke-width="1.6" fill="none" marker-end="url(#arch-arrow-narrow)" />
    </svg>
    <figcaption>
      {{ en
        ? 'A simplified reading model. Principles also apply directly to the entry point and to every playbook.'
        : 'Uproszczony model ułatwiający naukę. Zasady dotyczą również samego punktu wejścia i każdego playbooka.' }}
    </figcaption>
  </figure>
</template>
