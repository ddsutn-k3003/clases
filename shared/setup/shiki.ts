import { defineShikiSetup } from '@slidev/types'

// Tema de código de la cátedra: panel oscuro con la paleta de sintaxis de la charla.
// El fondo lo fija index.css (--code-bg); acá van los colores de cada tipo de token.
const ddsi = {
  name: 'ddsi-oscuro',
  type: 'dark',
  colors: { 'editor.background': '#0c1326', 'editor.foreground': '#cdd6e8' },
  tokenColors: [
    { scope: ['comment', 'punctuation.definition.comment'], settings: { foreground: '#6f7a96', fontStyle: 'italic' } },
    { scope: ['keyword', 'storage', 'storage.type', 'storage.modifier', 'keyword.operator.new', 'constant.language'], settings: { foreground: '#b98cff' } },
    { scope: ['entity.name.type', 'entity.name.class', 'support.class', 'support.type', 'entity.other.inherited-class'], settings: { foreground: '#5bc7ff' } },
    { scope: ['string', 'string.quoted', 'constant.character'], settings: { foreground: '#9de86b' } },
    { scope: ['entity.name.function', 'support.function', 'meta.function-call'], settings: { foreground: '#febc2e' } },
    { scope: ['constant.numeric'], settings: { foreground: '#ff9e7a' } },
    { scope: ['variable', 'variable.other', 'meta.definition.variable'], settings: { foreground: '#cdd6e8' } },
  ],
}

export default defineShikiSetup(() => ({
  themes: { dark: ddsi, light: ddsi },
}))
