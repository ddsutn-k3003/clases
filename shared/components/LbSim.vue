<script setup lang="ts">
// Simulación en vivo de clientes → load balancer → servidores, adaptada del material de Gastón Prieto
// (https://github.com/gastonprieto/presentacion-load-balancer). scene = nombre de la escena (spof, saturation,
// vertical, idea, rr, lc, health, sessions, lbha, dbneck...). El slot es el panel de la derecha: los controles
// usan las clases que espera cada escena (data-act, .seg[data-group], input[type=range], .stats, .strip, canvas.chart).
// La simulación corre solo mientras la diapositiva está visible.
import { onBeforeUnmount, onMounted, ref, watch } from 'vue'
import { useIsSlideActive } from '@slidev/client'
import { loadLb } from '../sims/lb/index'
import '../sims/lb/lbsim.css'

const props = withDefaults(defineProps<{ scene: string; hint?: string; panel?: number }>(), { panel: 340 })
const root = ref<HTMLElement>()
const active = useIsSlideActive()
const speed = ref(0.6)
const STEPS = [0.25, 0.4, 0.6, 0.8, 1, 1.5]
let inst: { start: () => void; stop: () => void } | null = null
let kit: any = null

function sync() {
  if (!inst) return
  if (active.value && !document.hidden) inst.start()
  else inst.stop()
}
function step(d: number) {
  const i = STEPS.indexOf(speed.value)
  speed.value = STEPS[Math.max(0, Math.min(STEPS.length - 1, (i < 0 ? 2 : i) + d))]
  if (kit) kit.NetKit.Speed.value = speed.value
}

onMounted(async () => {
  kit = await loadLb()
  if (!root.value) return
  speed.value = kit.NetKit.Speed.value
  inst = kit.Scenes[props.scene](root.value)
  // un slider con foco se queda con las flechas: se suelta al terminar de moverlo
  root.value.querySelectorAll('input[type=range]').forEach((r) => r.addEventListener('change', () => (r as HTMLElement).blur()))
  sync()
})
watch(active, sync)
const onVis = () => sync()
document.addEventListener('visibilitychange', onVis)
onBeforeUnmount(() => {
  document.removeEventListener('visibilitychange', onVis)
  inst?.stop()
})
</script>

<template>
  <div ref="root" class="lbsim" :style="{ gridTemplateColumns: `1fr ${panel}px` }">
    <div class="stage">
      <svg class="sim"></svg>
      <div v-if="hint" class="hint">{{ hint }}</div>
      <div class="vel">
        <button title="Más lento" @click="(e) => { step(-1); (e.target as HTMLElement).blur() }">−</button>
        <span>{{ String(speed).replace('.', ',') }}×</span>
        <button title="Más rápido" @click="(e) => { step(1); (e.target as HTMLElement).blur() }">+</button>
      </div>
    </div>
    <div class="panel"><slot /></div>
  </div>
</template>
