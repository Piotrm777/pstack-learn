import { defineConfig, type DefaultTheme } from 'vitepress'
import fs from 'node:fs'
import path from 'node:path'
import { fileURLToPath } from 'node:url'

type SitePage = { id: string; section: string; pl: string; en: string; title: { pl: string; en: string } }
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '../..')
const map = JSON.parse(fs.readFileSync(path.join(root, 'SITE_MAP.json'), 'utf8')) as { pages: SitePage[] }

type Catalog = Record<'playbooks' | 'principles' | 'skills', { id: string; pl: string; en: string; items: { id: string }[] }[]>
const catalog = JSON.parse(fs.readFileSync(path.join(root, 'docs/.vitepress/catalog.json'), 'utf8')) as Catalog

const sections = [
  { id: 'home', pl: 'Początek', en: 'Getting started' },
  { id: 'intro', pl: 'Wprowadzenie', en: 'Introduction' },
  { id: 'quality', pl: 'Inżynieria jakości', en: 'Code Quality' },
  { id: 'structure', pl: 'Struktura', en: 'Structure' },
  { id: 'entry', pl: 'Punkty wejścia', en: 'Entry points' },
  { id: 'agents', pl: 'Agenci', en: 'Agents' },
  { id: 'guide', pl: 'Oficjalny przewodnik', en: 'Official guide' },
  { id: 'benny', pl: 'Automatyzacja Benny', en: 'Benny automation' },
  { id: 'takeaways', pl: 'Podsumowanie', en: 'Takeaways' },
  { id: 'playbooks', pl: 'Playbooki', en: 'Playbooks' },
  { id: 'principles', pl: 'Zasady', en: 'Principles' },
  { id: 'skills', pl: 'Skille narzędziowe', en: 'Tool skills' }
]

function theme(en: boolean): DefaultTheme.Config {
  const p = en ? '/en' : ''
  return {
    nav: [
      { text: en ? 'Home' : 'Start', link: p + '/' },
      {
        text: en ? 'Introduction' : 'Wprowadzenie',
        activeMatch: p + '/(intro|structure|entry|agents)/.*',
        items: [
          { text: en ? 'What is pstack' : 'Czym jest pstack', link: p + '/intro/what-is-pstack' },
          { text: en ? 'How to read this guide' : 'Jak czytać ten przewodnik', link: p + '/intro/how-to-read' },
          { text: en ? 'Four-layer architecture' : 'Architektura czterech warstw', link: p + '/structure/architecture' },
          { text: en ? 'File structure' : 'Struktura plików', link: p + '/structure/physical' },
          { text: en ? 'Task lifecycle' : 'Przebieg zadania', link: p + '/structure/lifecycle' },
          { text: 'poteto-mode', link: p + '/entry/poteto-mode' },
          { text: en ? 'Agents' : 'Agenci', link: p + '/agents/poteto-agent' }
        ]
      },
      { text: en ? 'Code Quality' : 'Inżynieria jakości', link: p + '/quality/', activeMatch: p + '/quality/' },
      { text: en ? 'Official guide' : 'Przewodnik', link: p + '/guide/', activeMatch: p + '/guide/' },
      { text: 'Benny', link: p + '/benny/', activeMatch: p + '/benny/' },
      { text: en ? 'Playbooks' : 'Playbooki', link: p + '/playbooks/', activeMatch: p + '/playbooks/' },
      { text: en ? 'Principles' : 'Zasady', link: p + '/principles/', activeMatch: p + '/principles/' },
      { text: en ? 'Tool skills' : 'Skille', link: p + '/skills/', activeMatch: p + '/skills/' },
      { text: en ? 'Takeaways' : 'Podsumowanie', link: p + '/takeaways' }
    ],
    sidebar: sections
      .map(section => {
        const available = map.pages.filter(page => page.section === section.id && fs.existsSync(path.join(root, en ? page.en : page.pl)))
        const item = (page: SitePage) => ({
          text: page.title[en ? 'en' : 'pl'].replace(/\x60/g, ''),
          link: page.id === 'home' ? p + '/' : p + '/' + page.id.replace(/\/index$/, '/'),
        })
        if (section.id === 'playbooks' || section.id === 'principles' || section.id === 'skills') {
          const byId = new Map(available.map(page => [page.id, page]))
          const items: DefaultTheme.SidebarItem[] = []
          const overview = byId.get(section.id + '/index')
          if (overview) items.push({ ...item(overview), text: en ? 'Overview' : 'Przegląd' })
          const placed = new Set(overview ? [overview.id] : [])
          for (const category of catalog[section.id]) {
            const children = category.items.flatMap(entry => {
              const page = byId.get(entry.id)
              if (!page) return []
              placed.add(page.id)
              return [item(page)]
            })
            if (children.length) items.push({ text: en ? category.en : category.pl, collapsed: false, items: children })
          }
          for (const page of available) if (!placed.has(page.id)) items.push(item(page))
          return { text: en ? section.en : section.pl, items }
        }
        return { text: en ? section.en : section.pl, items: available.map(item) }
      })
      .filter(group => group.items.length > 0),
    outline: { level: [2, 3], label: en ? 'On this page' : 'Na tej stronie' },
    docFooter: { prev: en ? 'Previous' : 'Poprzednia', next: en ? 'Next' : 'Następna' },
    darkModeSwitchLabel: en ? 'Appearance' : 'Wygląd',
    lightModeSwitchTitle: en ? 'Switch to light theme' : 'Włącz jasny motyw',
    darkModeSwitchTitle: en ? 'Switch to dark theme' : 'Włącz ciemny motyw',
    sidebarMenuLabel: en ? 'Menu' : 'Menu',
    returnToTopLabel: en ? 'Return to top' : 'Wróć na górę',
    langMenuLabel: en ? 'Change language' : 'Zmień język',
    skipToContentLabel: en ? 'Skip to content' : 'Przejdź do treści',
    notFound: en
      ? { title: 'Page not found', quote: 'This page does not exist.', linkLabel: 'Go to home', linkText: 'Back to home' }
      : { title: 'Nie znaleziono strony', quote: 'Ta strona nie istnieje.', linkLabel: 'Przejdź do strony głównej', linkText: 'Wróć na stronę główną' },
    footer: {
      message: en
        ? 'Unofficial guide to pstack 0.15.51. Original pstack by Lauren Tan, MIT license.'
        : 'Nieoficjalny przewodnik po pstack 0.15.51. Autorka oryginalnego pstack: Lauren Tan, licencja MIT.',
      copyright: 'pstack 0.15.51'
    }
  }
}

const plSearch = {
  translations: {
    button: { buttonText: 'Szukaj', buttonAriaLabel: 'Szukaj' },
    modal: {
      displayDetails: 'Pokaż szczegółową listę',
      resetButtonTitle: 'Wyczyść wyszukiwanie',
      backButtonTitle: 'Zamknij wyszukiwanie',
      noResultsText: 'Brak wyników dla',
      footer: {
        selectText: 'wybierz',
        selectKeyAriaLabel: 'enter',
        navigateText: 'nawiguj',
        navigateUpKeyAriaLabel: 'strzałka w górę',
        navigateDownKeyAriaLabel: 'strzałka w dół',
        closeText: 'zamknij',
        closeKeyAriaLabel: 'escape'
      }
    }
  }
}

export default defineConfig({
  title: 'pstack',
  description: 'Przewodnik po pstack 0.15.51',
  lang: 'pl-PL',
  base: process.env.SITE_BASE || '/pstack-learn/',
  cleanUrls: true,
  lastUpdated: false,
  ignoreDeadLinks: false,
  appearance: true,
  srcExclude: ['sources/**'],
  head: [['link', { rel: 'icon', type: 'image/svg+xml', href: (process.env.SITE_BASE || '/pstack-learn/') + 'favicon.svg' }]],
  locales: {
    root: {
      label: 'PL',
      lang: 'pl-PL',
      title: 'pstack',
      titleTemplate: ':title | pstack',
      description: 'Polski przewodnik po pstack 0.15.51, zestawie instrukcji dla agentów programistycznych.',
      themeConfig: theme(false)
    },
    en: {
      label: 'EN',
      lang: 'en-US',
      link: '/en/',
      title: 'pstack',
      titleTemplate: ':title | pstack',
      description: 'An English guide to pstack 0.15.51, a collection of instructions for coding agents.',
      themeConfig: theme(true)
    }
  },
  themeConfig: {
    search: {
      provider: 'local',
      options: {
        ...plSearch,
        locales: {
          en: {
            translations: {
              button: { buttonText: 'Search', buttonAriaLabel: 'Search' },
              modal: {
                displayDetails: 'Display detailed list',
                resetButtonTitle: 'Reset search',
                backButtonTitle: 'Close search',
                noResultsText: 'No results for',
                footer: {
                  selectText: 'to select',
                  selectKeyAriaLabel: 'enter',
                  navigateText: 'to navigate',
                  navigateUpKeyAriaLabel: 'up arrow',
                  navigateDownKeyAriaLabel: 'down arrow',
                  closeText: 'to close',
                  closeKeyAriaLabel: 'escape'
                }
              }
            }
          }
        }
      }
    }
  },
  vite: {
    server: { host: '127.0.0.1' },
    preview: { host: '127.0.0.1' }
  }
})
