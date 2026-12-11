// Carga perezosa del motor de simulación de load balancing (scripts clásicos que cuelgan de window).
// Adaptado de https://github.com/gastonprieto/presentacion-load-balancer (Gastón Prieto, cátedra DDSI).
import { gsap } from 'gsap'
import Chart from 'chart.js/auto'

let ready: Promise<any> | null = null

export function loadLb(): Promise<any> {
  if (!ready) {
    ready = (async () => {
      const w = window as any
      w.gsap = gsap
      w.Chart = Chart
      await import('./sim.js')
      await import('./widgets.js')
      await import('./scenes.js')
      return { NetKit: w.NetKit, Scenes: w.Scenes }
    })()
  }
  return ready
}
