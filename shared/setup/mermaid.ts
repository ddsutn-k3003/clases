import { defineMermaidSetup } from '@slidev/types'

// Mermaid con la paleta de la cátedra: tinta sobre papel, sin relleno, trazo fino.
export default defineMermaidSetup(() => ({
  theme: 'base',
  themeVariables: {
    fontFamily: "'IBM Plex Sans Variable', 'IBM Plex Sans', system-ui, sans-serif",
    fontSize: '22px',
    background: '#f3efe6',
    primaryColor: '#f3efe6',
    primaryBorderColor: '#14120e',
    primaryTextColor: '#14120e',
    lineColor: '#14120e',
    secondaryColor: '#f3efe6',
    tertiaryColor: '#f3efe6',
  },
}))
