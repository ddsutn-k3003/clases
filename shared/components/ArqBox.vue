<script setup lang="ts">
// Elemento de un diagrama de arquitectura o de despliegue, dentro de un UmlCanvas.
// Se registra como las ClassBox, así que Rel puede unirlo con otros elementos por id.
// kind:
//   app      componente de software (con el ícono de componente UML)
//   db       base de datos (cilindro)
//   ext      sistema externo (borde discontinuo)
//   client   cliente o navegador
//   lb       load balancer
//   cluster  LB-Cluster: un nodo con la anotación «LB-Cluster» arriba y el componente adentro
//            (N réplicas de la misma app detrás de un load balancer)
//   node     nodo de despliegue (caja 3D); el contenido se dibuja aparte, encima
//   layer    franja de una capa, con el nombre a la izquierda
// Paleta: papel y tinta; hl resalta el elemento que se está explicando (uno por diagrama).
import { computed, inject } from 'vue'

const props = withDefaults(
  defineProps<{
    id?: string
    x: number
    y: number
    w?: number
    h?: number
    name: string
    sub?: string
    kind?: 'app' | 'db' | 'ext' | 'client' | 'lb' | 'cluster' | 'node' | 'layer'
    hl?: boolean
    tone?: string // obsoleto: se ignora
  }>(),
  { w: 220, h: 84, kind: 'app' },
)
const X = computed(() => Number(props.x))
const Y = computed(() => Number(props.y))
const W = computed(() => Number(props.w))
const H = computed(() => Number(props.h))
const reg = inject<Record<string, any>>('umlRegistry', {})
reg[props.id ?? props.name] = computed(() => ({ x: X.value, y: Y.value, w: W.value, h: H.value }))

const pal = computed(() =>
  props.hl ? { fill: 'var(--hl)', stroke: 'var(--rojo)', sw: 2.6 } : { fill: 'var(--paper)', stroke: 'var(--ink)', sw: 2 },
)
const cx = computed(() => X.value + W.value / 2)
const ty = computed(() => Y.value + H.value / 2 + (props.sub ? -4 : 9))
const D = 16 // profundidad de la caja 3D
// LB-Cluster: margen entre el nodo y el componente de adentro
const cl = computed(() => {
  const top = 40
  const pad = 18
  return { x: X.value + pad, y: Y.value + top, w: W.value - pad * 2, h: H.value - top - pad }
})
</script>

<template>
  <g>
    <!-- nodo de despliegue: caja 3D -->
    <template v-if="kind === 'node'">
      <path :d="`M${X} ${Y} l${D} ${-D} h${W} l${-D} ${D} Z M${X + W} ${Y} l${D} ${-D} v${H} l${-D} ${D} Z`" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" stroke-linejoin="round" />
      <rect :x="X" :y="Y" :width="W" :height="H" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" />
      <text :x="X + 14" :y="Y + 30" class="t-name" style="font-size: 22px">{{ name }}</text>
      <text v-if="sub" :x="X + 14" :y="Y + 54" class="t-mem" style="font-style: italic; fill: var(--muted)">{{ sub }}</text>
    </template>

    <!-- franja de una capa -->
    <template v-else-if="kind === 'layer'">
      <rect :x="X" :y="Y" :width="W" :height="H" rx="10" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" stroke-dasharray="10 7" />
      <text :x="X + 18" :y="Y + H / 2 + 9" class="t-name" style="font-size: 24px">{{ name }}</text>
    </template>

    <!-- base de datos: cilindro -->
    <template v-else-if="kind === 'db'">
      <path :d="`M${X} ${Y + 14} v${H - 28} a${W / 2} 14 0 0 0 ${W} 0 v${-(H - 28)}`" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" />
      <ellipse :cx="cx" :cy="Y + 14" :rx="W / 2" ry="14" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" />
      <text :x="cx" :y="Y + H / 2 + 18" text-anchor="middle" class="t-name">{{ name }}</text>
    </template>

    <!-- load balancer -->
    <template v-else-if="kind === 'lb'">
      <rect :x="X" :y="Y" :width="W" :height="H" :rx="H / 2" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" />
      <path :d="`M${X + 22} ${Y + H / 2} h18 M${X + 40} ${Y + H / 2} l14 -14 M${X + 40} ${Y + H / 2} l14 14 M${X + 40} ${Y + H / 2} h16`" fill="none" :stroke="pal.stroke" stroke-width="2" stroke-linecap="round" />
      <text :x="X + 66" :y="Y + H / 2 + 8" class="t-name">{{ name }}</text>
    </template>

    <!-- LB-Cluster: nodo 3D con la anotación arriba y el componente adentro -->
    <template v-else-if="kind === 'cluster'">
      <path :d="`M${X} ${Y} l${D} ${-D} h${W} l${-D} ${D} Z M${X + W} ${Y} l${D} ${-D} v${H} l${-D} ${D} Z`" fill="var(--paper)" :stroke="pal.stroke" :stroke-width="pal.sw" stroke-linejoin="round" />
      <rect :x="X" :y="Y" :width="W" :height="H" fill="var(--paper)" :stroke="pal.stroke" :stroke-width="pal.sw" />
      <text :x="cx" :y="Y + 28" text-anchor="middle" class="t-mem" style="fill: var(--muted)">LB-Cluster</text>
      <rect :x="cl.x" :y="cl.y" :width="cl.w" :height="cl.h" rx="6" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw" />
      <g :transform="`translate(${cl.x + cl.w - 30} ${cl.y + 8})`">
        <rect x="5" y="0" width="17" height="20" fill="var(--paper)" :stroke="pal.stroke" stroke-width="1.6" />
        <rect x="0" y="4" width="10" height="4" fill="var(--paper)" :stroke="pal.stroke" stroke-width="1.6" />
        <rect x="0" y="12" width="10" height="4" fill="var(--paper)" :stroke="pal.stroke" stroke-width="1.6" />
      </g>
      <text :x="cl.x + cl.w / 2" :y="cl.y + cl.h / 2 + (sub ? 2 : 9)" text-anchor="middle" class="t-name">{{ name }}</text>
      <text v-if="sub" :x="cl.x + cl.w / 2" :y="cl.y + cl.h / 2 + 28" text-anchor="middle" class="t-mem" style="fill: var(--muted)">{{ sub }}</text>
    </template>

    <!-- componente, sistema externo o cliente -->
    <template v-else>
      <rect :x="X" :y="Y" :width="W" :height="H" rx="8" :fill="pal.fill" :stroke="pal.stroke" :stroke-width="pal.sw"
        :stroke-dasharray="kind === 'ext' ? '11 8' : undefined" />
      <g v-if="kind === 'app'" :transform="`translate(${X + W - 34} ${Y + 10})`">
        <rect x="6" y="0" width="20" height="24" fill="var(--paper)" :stroke="pal.stroke" stroke-width="2" />
        <rect x="0" y="5" width="12" height="5" fill="var(--paper)" :stroke="pal.stroke" stroke-width="2" />
        <rect x="0" y="14" width="12" height="5" fill="var(--paper)" :stroke="pal.stroke" stroke-width="2" />
      </g>
      <g v-else-if="kind === 'client'" :transform="`translate(${X + W - 38} ${Y + 10})`">
        <rect x="0" y="0" width="28" height="19" rx="2" fill="var(--paper)" :stroke="pal.stroke" stroke-width="2" />
        <path d="M10 24 h8 M14 19 v5" :stroke="pal.stroke" stroke-width="2" />
      </g>
      <text :x="kind === 'app' || kind === 'client' ? X + (W - 30) / 2 : cx" :y="ty" text-anchor="middle" class="t-name">{{ name }}</text>
      <text v-if="sub" :x="kind === 'app' || kind === 'client' ? X + (W - 30) / 2 : cx" :y="ty + 26" text-anchor="middle" class="t-mem" style="fill: var(--muted)">{{ sub }}</text>
    </template>
  </g>
</template>
