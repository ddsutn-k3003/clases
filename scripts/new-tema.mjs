// Crea la carpeta de un tema nuevo con la estructura de la skill de diapositivas de la cátedra.
// Uso: npm run new -- observabilidad "Observabilidad"
// El id es el título del cronograma en minúsculas y con guiones; después hay que sumarlo a cronograma.json en su clase.
import { existsSync, mkdirSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { TEMAS_DIR } from './lib.mjs'

const [id, ...rest] = process.argv.slice(2)
if (!/^[a-z0-9-]+$/.test(id ?? '')) {
  console.error('Uso: npm run new -- observabilidad "Observabilidad"')
  process.exit(1)
}
const title = rest.join(' ') || id
const dir = join(TEMAS_DIR, id)
if (existsSync(dir)) {
  console.error(`Ya existe ${dir}`)
  process.exit(1)
}
mkdirSync(dir, { recursive: true })
writeFileSync(
  join(dir, 'slides.md'),
  `---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: ${title}
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Temas de la presentación.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 330 200"><text class="t" x="6" y="28">${id}</text><path pathLength="1" d="M6 36 q20 6 40 0 t40 0"/><rect pathLength="1" x="20" y="56" width="280" height="120" rx="4"/></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --${id}<span class="cur"></span></div>

# ${title}

<div class="sub rv3">Los temas de la presentación</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Primer bloque</div><div class="h-q">¿Qué pregunta responde?</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Segundo bloque</div><div class="h-q">¿Qué pregunta responde?</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Tercer bloque</div><div class="h-q">¿Qué pregunta responde?</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">La regla de la presentación, en una frase.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 150"><rect pathLength="1" x="10" y="10" width="120" height="44" rx="4"/><path pathLength="1" d="M70 56 v34"/><rect pathLength="1" x="10" y="96" width="120" height="44" rx="4"/></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// primer bloque</div>

# Título del <span class="r">bloque</span>

<p class="q">Una línea que diga de qué se trata.</p>

---

# Primera diapositiva

<p class="lead">Una idea por diapositiva.</p>

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">Lo esencial, en <strong>una línea</strong>.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>Autor, A. <em>Título</em>. Editorial.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">Una frase que resuma la presentación.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
`,
)
writeFileSync(
  join(dir, 'apunte.md'),
  `# ${title}

## Objetivo

Una oración que diga qué se busca comprender con este tema.

## Introducción

## Resumen

## Referencias
`,
)
console.log(`Creado ${dir} (slides.md y apunte.md). Sumalo a cronograma.json en su clase.`)
