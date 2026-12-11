import { existsSync, readdirSync, readFileSync } from 'node:fs'
import { join, resolve } from 'node:path'
import { fileURLToPath } from 'node:url'

export const ROOT = resolve(fileURLToPath(import.meta.url), '..', '..')
export const CLASES_DIR = join(ROOT, 'clases')

/**
 * Devuelve las clases (carpetas C01-nombre con slides.md), ordenadas por número.
 * Las carpetas X00-nombre quedan para material de prueba (extra: true).
 */
export function listClasses() {
  if (!existsSync(CLASES_DIR)) return []
  return readdirSync(CLASES_DIR, { withFileTypes: true })
    .filter((d) => d.isDirectory() && /^[CX]\d{2}-/.test(d.name))
    .filter((d) => existsSync(join(CLASES_DIR, d.name, 'slides.md')))
    .map((d) => {
      const dir = join(CLASES_DIR, d.name)
      const entry = join(dir, 'slides.md')
      const text = readFileSync(entry, 'utf8')
      const m = text.match(/^---\n([\s\S]*?)\n---/)
      const rawTitle = m?.[1].match(/^title:\s*(.+)$/m)?.[1]?.trim() ?? d.name
      const title = rawTitle.replace(/^[CX]\d{2}\s*-\s*/, '')
      return {
        id: d.name,
        num: d.name.slice(0, 3),
        dir,
        entry,
        title,
        extra: d.name.startsWith('X'),
        // apunte.pdf y practica.pdf se generan con `npm run apunte -- C01` (y `-- C04 --doc practica`)
        apunte: existsSync(join(dir, 'apunte.pdf')) ? join(dir, 'apunte.pdf') : null,
        practica: existsSync(join(dir, 'practica.pdf')) ? join(dir, 'practica.pdf') : null,
      }
    })
    .sort((a, b) => a.id.localeCompare(b.id))
}

/** Resuelve "C01" o "C01-uml" a una clase. */
export function findClass(query) {
  const all = listClasses()
  return all.find((c) => c.id === query || c.id.startsWith(`${query}-`))
}
