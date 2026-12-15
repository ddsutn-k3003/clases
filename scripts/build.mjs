// Construye todas las presentaciones en dist/<tema>/ y genera dist/index.html y dist/classes.json.
// Uso: npm run build                         -> diapositivas (HTML) y apuntes publicados
//      npm run export                        -> además el PDF de las diapositivas
//      node scripts/build.mjs uml T5         -> solo esos temas (id, comienzo del id o código del cronograma)
//      BASE=/clases/ npm run build           (base de GitHub Pages; por defecto /clases/)
import { spawnSync } from 'node:child_process'
import { copyFileSync, existsSync, mkdirSync, rmSync, writeFileSync } from 'node:fs'
import { join } from 'node:path'
import { findTema, leerCronograma, listTemas, ROOT } from './lib.mjs'
import { copyFonts } from './site.mjs'
import { renderLanding } from './landing.mjs'

const args = process.argv.slice(2)
const withPdf = args.includes('--pdf')
const pedidos = args.filter((a) => !a.startsWith('--'))
const base = (process.env.BASE ?? '/clases/').replace(/\/?$/, '/')
const dist = join(ROOT, 'dist')
rmSync(dist, { recursive: true, force: true })
mkdirSync(dist, { recursive: true })
copyFonts(dist)

const todos = listTemas()
if (todos.length === 0) {
  console.error('No hay temas en temas/')
  process.exit(1)
}
const temas = pedidos.length ? pedidos.map((q) => findTema(q) ?? (console.error(`No existe el tema ${q}`), process.exit(1))) : todos

for (const t of temas) {
  console.log(`\n== ${t.id} ==`)
  const out = join(dist, t.id)
  let r = spawnSync('npx', ['slidev', 'build', t.entry, '--base', `${base}${t.id}/`, '--out', out], { cwd: ROOT, stdio: 'inherit' })
  if (r.status !== 0) process.exit(r.status ?? 1)

  // El apunte y la práctica (PDF) se generan aparte con `npm run apunte -- <tema>` y se suben al repositorio.
  if (t.apunte) copyFileSync(t.apunte, join(out, 'apunte.pdf'))
  if (t.practica) copyFileSync(t.practica, join(out, 'practica.pdf'))

  if (withPdf) {
    // Un PDF que falla no debe impedir publicar el sitio.
    r = spawnSync('npx', ['slidev', 'export', t.entry, '--output', join(out, 'diapositivas.pdf')], { cwd: ROOT, stdio: 'inherit' })
    if (r.status !== 0) console.warn(`(!) No se pudo exportar el PDF de diapositivas de ${t.id}`)
  }
}

const publicados = todos.filter((t) => existsSync(join(dist, t.id, 'index.html')))
writeFileSync(join(dist, 'index.html'), renderLanding(publicados, dist))

// Manifiesto que lee la portada del curso (ddsutn-k3003.github.io): una entrada por presentación, en el orden de las clases.
const pdf = (t, f) => (existsSync(join(dist, t.id, f)) ? `${t.id}/${f}` : null)
const presentaciones = publicados.filter((t) => !t.extra).map((t) => ({
  id: t.id,
  clase: t.clase,
  fecha: t.fecha,
  modalidad: t.modalidad,
  orden: t.orden,
  codigo: t.codigo,
  title: t.title,
  slides: `${t.id}/`,
  apunte: pdf(t, 'apunte.pdf'),
  practica: pdf(t, 'practica.pdf'),
  pdf: pdf(t, 'diapositivas.pdf'),
}))
const cron = leerCronograma()
const clases = cron.clases
  .map((c) => ({ clase: c.clase, fecha: c.fecha, modalidad: c.modalidad ?? null, presentaciones: presentaciones.filter((p) => p.clase === c.clase).map((p) => p.id) }))
  .filter((c) => c.presentaciones.length)
writeFileSync(join(dist, 'classes.json'), JSON.stringify({ generated: new Date().toISOString(), anio: cron.anio, presentaciones, clases }, null, 2))
console.log(`\nListo: dist/index.html (${publicados.length} presentaciones)`)
