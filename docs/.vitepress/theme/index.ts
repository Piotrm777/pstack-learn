import { h } from 'vue'
import DefaultTheme from 'vitepress/theme'
import LanguageSwitch from './LanguageSwitch.vue'
import GuideBox from './GuideBox.vue'
import SourceDoc from './SourceDoc.vue'
import ArchitectureDiagram from './ArchitectureDiagram.vue'
import HomePage from './HomePage.vue'
import DocFooterNote from './DocFooterNote.vue'
import FlowDiagram from './FlowDiagram.vue'
import CatalogGrid from './CatalogGrid.vue'
import SectionHero from './SectionHero.vue'
import SidebarFocus from './SidebarFocus.vue'
import './style.css'

export default {
  extends: DefaultTheme,
  Layout: () =>
    h(DefaultTheme.Layout, null, {
      'nav-bar-content-after': () => h(LanguageSwitch),
      'doc-after': () => h(DocFooterNote),
      'layout-bottom': () => h(SidebarFocus)
    }),
  enhanceApp({ app }) {
    app.component('GuideBox', GuideBox)
    app.component('CatalogGrid', CatalogGrid)
    app.component('SectionHero', SectionHero)
    app.component('SourceDoc', SourceDoc)
    app.component('ArchitectureDiagram', ArchitectureDiagram)
    app.component('HomePage', HomePage)
    app.component('FlowDiagram', FlowDiagram)
  }
}
