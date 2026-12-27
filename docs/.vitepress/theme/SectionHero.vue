<script setup lang="ts">
import { computed } from 'vue'
import { useData } from 'vitepress'

const props = defineProps<{ section: 'playbooks' | 'principles' | 'skills' }>()
const { lang } = useData()
const content = computed(() => {
  const en = lang.value === 'en-US'
  if (props.section === 'playbooks') return en ? {
    badge: '22 playbooks · pstack 0.15.51',
    lead: 'Describe the goal.',
    accent: 'The agent chooses the path.',
    stats: [['22', 'Playbooks'], ['7', 'Categories'], ['24', 'Principles applied across them']]
  } : {
    badge: '22 playbooki · pstack 0.15.51',
    lead: 'Opisz cel.',
    accent: 'Agent dobierze sposób pracy.',
    stats: [['22', 'Playbooki'], ['7', 'Kategorie'], ['24', 'Zasady stosowane w playbookach']]
  }
  if (props.section === 'skills') return en ? {
    badge: '35 tool skills · pstack 0.15.51',
    lead: 'One specific activity.',
    accent: 'A result backed by evidence.',
    stats: [['35', 'Tool skills'], ['7', 'Categories'], ['2', 'Languages: Polish and English']]
  } : {
    badge: '35 skilli narzędziowych · pstack 0.15.51',
    lead: 'Jedna konkretna czynność.',
    accent: 'Wynik potwierdzony dowodami.',
    stats: [['35', 'Skille narzędziowe'], ['7', 'Kategorie'], ['2', 'Języki: polski i angielski']]
  }
  return en ? {
    badge: '24 principles · pstack 0.15.51',
    lead: 'One set of principles.',
    accent: 'Every decision explained.',
    stats: [['10', 'Core'], ['6', 'Architecture'], ['8', 'Verification, delegation, and meta']]
  } : {
    badge: '24 zasady · pstack 0.15.51',
    lead: 'Wspólne zasady.',
    accent: 'Każda decyzja uzasadniona.',
    stats: [['10', 'Podstawowe'], ['6', 'Architektura'], ['8', 'Weryfikacja, delegowanie i meta']]
  }
})
</script>

<template>
  <div class="section-hero">
    <span class="hero__badge"><span class="hero__dot"></span>{{ content.badge }}</span>
    <div class="section-hero__title">{{ content.lead }} <span class="gradient-text">{{ content.accent }}</span></div>
    <dl class="section-hero__stats">
      <div v-for="s in content.stats" :key="s[1]" class="stats__card">
        <dt>{{ s[1] }}</dt>
        <dd>{{ s[0] }}</dd>
      </div>
    </dl>
  </div>
</template>

<style scoped>
.section-hero {
  margin: 24px 0;
  padding: 32px;
  border-radius: 24px;
  background:
    radial-gradient(ellipse 60% 90% at 90% 10%, rgba(160,70,225,.28), transparent),
    radial-gradient(ellipse 50% 90% at 0% 100%, rgba(239,89,9,.22), transparent),
    #090909;
  color: #FDFDFD;
}
.section-hero__title { margin-top: 18px; color: #FDFDFD; font-size: clamp(26px, 3vw, 36px); font-weight: 600; line-height: 1.15; letter-spacing: -.03em; }
.section-hero__stats { display: grid; grid-template-columns: repeat(3, minmax(0, 1fr)); gap: 12px; margin: 24px 0 0; }
.section-hero__stats .stats__card { padding: 14px 16px; }
.section-hero__stats dd { font-size: 26px; }
.section-hero__stats dt { font-size: 13px; line-height: 1.4; }
@media (max-width: 640px) {
  .section-hero { padding: 22px 18px; }
  .section-hero__stats { grid-template-columns: 1fr; }
  .section-hero__stats .stats__card { flex-direction: row-reverse; align-items: center; justify-content: flex-end; gap: 12px; }
}
</style>
