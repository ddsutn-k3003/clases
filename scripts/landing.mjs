// Genera la página principal (dist/index.html): las presentaciones agrupadas por clase, en el orden del cronograma.
import { existsSync } from 'node:fs'
import { join } from 'node:path'
import { escapeHtml, fontFaces, TOKENS } from './site.mjs'

const CSS = `
header.hero{position:relative;overflow:hidden;padding:64px 24px 48px;border-bottom:2px solid var(--ink);
  background-image:linear-gradient(var(--grilla) 1px,transparent 1px),linear-gradient(90deg,var(--grilla) 1px,transparent 1px);background-size:36px 36px}
.inner{max-width:1080px;margin:0 auto}
.sig{font-family:var(--font-mono);font-weight:600;font-size:18px;color:var(--rojo)}
h1{font-family:var(--font-display);font-weight:700;letter-spacing:-.035em;font-size:clamp(38px,6vw,64px);line-height:1;margin:14px 0 14px}
h1 .r{color:var(--rojo)}
.meta{font-size:19px;color:var(--muted);margin:0}
main{max-width:1080px;margin:0 auto;padding:40px 24px 80px}
h2{font-family:var(--font-display);font-weight:700;letter-spacing:-.03em;font-size:30px;margin:52px 0 6px}
h2:first-child{margin-top:0}
.sub{color:var(--muted);margin:0 0 18px}
.clase{display:grid;grid-template-columns:150px 1fr;gap:24px;padding:26px 0;border-top:1px solid var(--linea)}
.clase:first-of-type{border-top:2px solid var(--ink)}
.clase .n{font-family:var(--font-mono);font-weight:600;color:var(--rojo);font-size:15px}
.clase .f{font-family:var(--font-display);font-weight:700;font-size:26px;letter-spacing:-.03em;line-height:1.1;margin-top:4px}
.clase .v{font-size:14px;color:var(--muted)}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:16px}
.card{border:2px solid var(--ink);border-radius:12px;padding:16px 18px 14px;display:flex;flex-direction:column;gap:10px}
.card .cod{font-family:var(--font-mono);font-weight:600;font-size:14px;color:var(--rojo)}
.card h3{font-family:var(--font-display);font-weight:700;letter-spacing:-.03em;font-size:22px;line-height:1.15;margin:0}
.links{display:flex;flex-wrap:wrap;gap:8px;margin-top:auto}
.links a{font-size:15px;font-weight:600;text-decoration:none;border:2px solid var(--ink);border-radius:999px;padding:2px 14px;color:var(--ink)}
.links a.main{background:var(--rojo);border-color:var(--rojo);color:var(--paper)}
.links a:hover{background:var(--ink);border-color:var(--ink);color:var(--paper)}
.help{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:14px;margin-top:14px}
.help div{border-left:5px solid var(--rojo);padding:6px 14px}
kbd{font-family:var(--font-mono);font-size:.85em;border:1.5px solid var(--ink);border-bottom-width:3px;border-radius:5px;padding:0 6px}
footer{border-top:2px solid var(--ink);padding:22px 24px 40px;text-align:center;color:var(--muted);font-size:15px}
`

const dd = (f) => (f ? `${f.slice(8, 10)}/${f.slice(5, 7)}` : '')

function card(t, dist) {
  const l = [`<a class="main" href="${t.id}/">Diapositivas</a>`]
  for (const [f, txt] of [['apunte.pdf', 'Apunte'], ['practica.pdf', 'Práctica'], ['diapositivas.pdf', 'PDF']]) {
    if (existsSync(join(dist, t.id, f))) l.push(`<a href="${t.id}/${f}">${txt}</a>`)
  }
  return `<article class="card"><span class="cod">${escapeHtml(t.codigo ?? '›//')}</span><h3>${escapeHtml(t.title)}</h3><div class="links">${l.join('')}</div></article>`
}

export function renderLanding(temas, dist) {
  const clases = []
  for (const t of temas.filter((x) => !x.extra)) {
    let c = clases.find((x) => x.clase === t.clase)
    if (!c) clases.push((c = { clase: t.clase, fecha: t.fecha, modalidad: t.modalidad, temas: [] }))
    c.temas.push(t)
  }
  const bloques = clases
    .map((c) => `<section class="clase" id="clase-${c.clase}"><div><div class="n">clase ${String(c.clase).padStart(2, '0')}</div><div class="f">${dd(c.fecha)}</div>${c.modalidad ? `<div class="v">${escapeHtml(c.modalidad)}</div>` : ''}</div><div class="grid">${c.temas.map((t) => card(t, dist)).join('')}</div></section>`)
    .join('\n')
  return `<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Clases · Diseño de Sistemas de Información · K3003</title>
<style>
${fontFaces('fonts/')}
${TOKENS}
${CSS}
</style>
</head>
<body>
<header class="hero"><div class="inner">
<div class="sig">&gt; ddsi --clases</div>
<h1>Diseño de Sistemas de <span class="r">Información</span></h1>
<p class="meta">UTN FRBA · Curso K3003 · Sábados por la mañana. Las presentaciones de cada clase, con su apunte.</p>
</div></header>
<main>
<h2>Clases</h2>
<p class="sub">Cada clase tiene una o más presentaciones, una por tema del cronograma. Las restantes se publican a medida que avanza la cursada.</p>
${bloques}
<h2>Cómo usar las diapositivas</h2>
<div class="help">
<div><kbd>←</kbd> <kbd>→</kbd> para avanzar y retroceder. Cada pulsación revela el siguiente paso.</div>
<div><kbd>o</kbd> muestra todas las diapositivas en una grilla.</div>
<div><kbd>f</kbd> pasa a pantalla completa.</div>
<div>El apunte de cada presentación se descarga en PDF.</div>
</div>
</main>
<footer>Cátedra de Diseño de Sistemas de Información · UTN FRBA · <a href="https://ddsutn-k3003.github.io/">Página del curso</a></footer>
</body>
</html>
`
}
