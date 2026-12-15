// Estilos y utilidades compartidos por la página principal del repositorio de clases.
import { copyFileSync, mkdirSync } from 'node:fs'
import { join } from 'node:path'
import { ROOT } from './lib.mjs'

// [paquete, familia, estilo, peso, archivo]
const FONTS = [
  ['@fontsource-variable/sora', 'Sora', 'normal', '100 800', 'sora-latin-wght-normal.woff2'],
  ['@fontsource-variable/ibm-plex-sans', 'IBM Plex Sans', 'normal', '100 700', 'ibm-plex-sans-latin-wght-normal.woff2'],
  ['@fontsource-variable/ibm-plex-sans', 'IBM Plex Sans', 'italic', '100 700', 'ibm-plex-sans-latin-wght-italic.woff2'],
  ['@fontsource/ibm-plex-mono', 'IBM Plex Mono', 'normal', '400', 'ibm-plex-mono-latin-400-normal.woff2'],
  ['@fontsource/ibm-plex-mono', 'IBM Plex Mono', 'normal', '600', 'ibm-plex-mono-latin-600-normal.woff2'],
  ['@fontsource-variable/caveat', 'Caveat', 'normal', '400 700', 'caveat-latin-wght-normal.woff2'],
]

/** Copia las tipografías a dist/fonts. */
export function copyFonts(dist) {
  const out = join(dist, 'fonts')
  mkdirSync(out, { recursive: true })
  for (const [pkg, , , , file] of FONTS) copyFileSync(join(ROOT, 'node_modules', pkg, 'files', file), join(out, file))
}

export function fontFaces(fontBase) {
  return FONTS.map(
    ([, family, style, weight, file]) =>
      `@font-face{font-family:'${family}';font-style:${style};font-weight:${weight};font-display:swap;src:url('${fontBase}${file}') format('woff2')}`,
  ).join('\n')
}

// Misma paleta que las diapositivas: papel, tinta y un solo acento rojo.
export const TOKENS = `
:root{--font-display:'Sora',system-ui,sans-serif;--font-body:'IBM Plex Sans',system-ui,sans-serif;--font-mono:'IBM Plex Mono',ui-monospace,monospace;--font-hand:'Caveat',cursive;
--paper:#f3efe6;--ink:#14120e;--muted:#54504a;--rojo:#b4182d;--tinte:#f0d9d6;--linea:rgba(20,18,14,.16);--grilla:rgba(20,18,14,.09)}
*{box-sizing:border-box}
body{margin:0;font-family:var(--font-body);color:var(--ink);background:var(--paper);line-height:1.55}
a{color:var(--rojo)}
`

export const escapeHtml = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;')
