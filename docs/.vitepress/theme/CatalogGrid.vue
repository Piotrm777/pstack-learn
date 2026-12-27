<script setup lang="ts">
import { computed } from 'vue'
import { useData, withBase } from 'vitepress'
import catalog from '../catalog.json'
import map from '../../../SITE_MAP.json'

const props = defineProps<{ section: 'playbooks' | 'principles' | 'skills'; category: string }>()
const { lang } = useData()
const en = computed(() => lang.value === 'en-US')

const items = computed(() => {
  const group = catalog[props.section].find(c => c.id === props.category)
  if (!group) throw new Error('Unknown catalog category: ' + props.section + '/' + props.category)
  return group.items.map(item => {
    const page = map.pages.find(p => p.id === item.id)!
    const slug = item.id.split('/')[1]
    return {
      href: withBase((en.value ? '/en/' : '/') + item.id),
      title: page.title[en.value ? 'en' : 'pl'],
      description: item[en.value ? 'en' : 'pl'],
      code: props.section === 'principles' ? 'principle-' + slug : slug
    }
  })
})
</script>

<template>
  <div class="catalog-grid">
    <a v-for="item in items" :key="item.href" :href="item.href" class="card card--link catalog-card">
      <span class="catalog-card__title">{{ item.title }}</span>
      <span class="catalog-card__desc">{{ item.description }}</span>
      <code class="catalog-card__code">{{ props.section === 'skills' ? '/' + item.code : item.code }}</code>
    </a>
  </div>
</template>

<style scoped>
.catalog-grid { display: grid; grid-template-columns: repeat(2, minmax(0, 1fr)); gap: 16px; margin: 20px 0 28px; }
.vp-doc a.catalog-card { margin: 0; padding: 20px 22px; gap: 8px; text-decoration: none; color: var(--bl-text); }
.catalog-card__title { color: var(--bl-heading); font-size: 17px; font-weight: 600; line-height: 1.35; letter-spacing: -.015em; }
.catalog-card__desc { font-size: 14px; line-height: 1.55; }
.vp-doc .catalog-card__code { margin-top: auto; padding: 8px 0 0; background: none; color: var(--vp-c-brand-1); font-size: 12px; overflow-wrap: anywhere; max-width: 100%; }
@media (max-width: 640px) {
  .catalog-grid { grid-template-columns: 1fr; }
}
</style>
