// Uso: npm run dev -- unified-modeling-language   (también sirve el comienzo del id o el código: npm run dev -- T2)
import { spawn } from 'node:child_process'
import { findTema, listTemas, ROOT } from './lib.mjs'

const query = process.argv[2]
const tema = query ? findTema(query) : undefined
if (!tema) {
  console.log('Indicá el tema. Temas disponibles:')
  for (const t of listTemas()) console.log(`  ${t.clase ? `C${String(t.clase).padStart(2, '0')}` : 'extra'}  ${(t.codigo ?? '').padEnd(4)} ${t.id}`)
  process.exit(query ? 1 : 0)
}
spawn('npx', ['slidev', tema.entry, '--open'], { cwd: ROOT, stdio: 'inherit' })
