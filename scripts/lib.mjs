import { existsSync, readFileSync, readdirSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

export const ROOT = resolve(fileURLToPath(import.meta.url), '..', '..')
export const TEMAS_DIR = join(ROOT, 'temas')
export const CRONOGRAMA = join(ROOT, 'cronograma.json')

/** El orden de las clases y sus temas (cronograma.json). */
export function leerCronograma() {
  return JSON.parse(readFileSync(CRONOGRAMA, 'utf8'))
}

/**
 * Las presentaciones, una por tema, en el orden del cronograma.
 * Cada tema vive en temas/<id>/ (slides.md, apunte.md, figuras.py, opcional practica.md) y no sabe en qué clase se da:
 * eso lo dice cronograma.json. Una carpeta que no figura en el cronograma queda al final, como extra.
 */
export function listTemas() {
  const cron = leerCronograma()
  const carpetas = existsSync(TEMAS_DIR)
    ? readdirSync(TEMAS_DIR, { withFileTypes: true }).filter((d) => d.isDirectory() && existsSync(join(TEMAS_DIR, d.name, 'slides.md'))).map((d) => d.name)
    : []
  const temas = []
  const vistos = new Set()
  for (const c of cron.clases) {
    c.temas.forEach((t, i) => {
      if (vistos.has(t.id) || !carpetas.includes(t.id)) return
      vistos.add(t.id)
      temas.push(info(t.id, { ...t, clase: c.clase, fecha: c.fecha, modalidad: c.modalidad ?? null, orden: i + 1 }))
    })
  }
  for (const id of carpetas.filter((x) => !vistos.has(x)).sort()) temas.push(info(id, { id, extra: true }))
  return temas
}

/** Temas del cronograma que todavía no tienen carpeta. */
export function temasPendientes() {
  const hechos = new Set(listTemas().map((t) => t.id))
  return leerCronograma().clases.flatMap((c) => c.temas.filter((t) => !hechos.has(t.id)).map((t) => ({ ...t, clase: c.clase })))
}

function info(id, meta) {
  const dir = join(TEMAS_DIR, id)
  const entry = join(dir, 'slides.md')
  const fm = readFileSync(entry, 'utf8').match(/^---\n([\s\S]*?)\n---/)?.[1] ?? ''
  const title = meta.titulo ?? fm.match(/^title:\s*(.+)$/m)?.[1]?.trim() ?? id
  return {
    id,
    dir,
    entry,
    title,
    codigo: meta.codigo ?? null,
    clase: meta.clase ?? null,
    fecha: meta.fecha ?? null,
    modalidad: meta.modalidad ?? null,
    orden: meta.orden ?? null,
    extra: Boolean(meta.extra),
    // apunte.pdf y practica.pdf se generan con `npm run apunte -- <tema>` (y `-- <tema> --doc practica`)
    apunte: existsSync(join(dir, 'apunte.pdf')) ? join(dir, 'apunte.pdf') : null,
    practica: existsSync(join(dir, 'practica.pdf')) ? join(dir, 'practica.pdf') : null,
  }
}

/** Resuelve un tema por id, por el comienzo del id o por su código del cronograma (T2). */
export function findTema(query) {
  const all = listTemas()
  const q = query.toLowerCase()
  return all.find((t) => t.id === q) ?? all.find((t) => t.codigo?.toLowerCase() === q) ?? all.find((t) => t.id.startsWith(q))
}
