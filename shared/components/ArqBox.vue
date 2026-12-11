<script setup lang="ts">
// Elemento de un diagrama de arquitectura o de despliegue, dentro de un UmlCanvas.
// Se registra como las ClassBox, así que Rel puede unirlo con otros elementos por id.
// kind:
//   app      componente de software (con el ícono de componente UML)
//   db       base de datos (cilindro)
//   ext      sistema externo (borde discontinuo)
//   client   cliente o navegador
//   lb       load balancer
//   cluster  LB-Cluster: N réplicas de la misma app detrás de un load balancer
//   node     nodo de despliegue (caja 3D); el contenido se dibuja aparte, encima
//   layer    franja de una capa, con el nombre a la izquierda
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
    tone?: 'rosa' | 'gris' | 'azul' | 'blanco'
  }>(),
  { w: 220, h: 84, kind: 'app', tone: 'rosa' },
)
const X = computed(() => Number(props.x))
const Y = computed(() => Number(props.y))
const W = computed(() => Number(props.w))
const H = computed(() => Number(props.h))
const reg = inject<Record<string, any>>('umlRegistry', {})
reg[props.id ?? props.name] = computed(() => ({ x: X.value, y: Y.value, w: W.value, h: H.value }))

const pal = computed(() => {
  const t = {
    rosa: { fill: '#fbe9eb', stroke: '#7a1f2b' },
    gris: { fill: '#f1efef', stroke: '#3b3b3f' },
    azul: { fill: '#e3eef8', stroke: '#1f4e79' },
    blanco: { fill: '#ffffff', stroke: '#3b3b3f' },
  }[props.kind === 'node' ? 'azul' : props.kind === 'ext' ? 'gris' : props.tone]
  return props.hl ? { fill: '#f6cfd5', stroke: '#b4182d' } : t
})
const cx = computed(() => X.value + W.value / 2)
const ty = computed(() => Y.value + H.value / 2 + (props.sub ? -4 : 9))
const D = 16 // profundidad de la caja 3D
</script>

<template>
  <g>
    <!-- nodo de despliegue: caja 3D -->
    <template v-if="kind === 'node'">
      <path :d="`M${X} ${Y} l${D} ${-D} h${W} v${H} l${-D} ${D}`" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3" stroke-linejoin="round" opacity=".7" />
      <path :d="`M${X} ${Y} l${D} ${-D} h${W} l${-D} ${D} Z M${X + W} ${Y} l${D} ${-D} v${H} l${-D} ${D} Z`" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3" stroke-linejoin="round" />
      <rect :x="X" :y="Y" :width="W" :height="H" fill="#fff" :stroke="pal.stroke" stroke-width="3" />
      <text :x="X + 14" :y="Y + 30" class="t-name" style="font-size: 22px">{{ name }}</text>
      <text v-if="sub" :x="X + 14" :y="Y + 54" class="t-mem" style="font-style: italic; fill: #5a5557">{{ sub }}</text>
    </template>

    <!-- franja de una capa -->
    <template v-else-if="kind === 'layer'">
      <rect :x="X" :y="Y" :width="W" :height="H" rx="10" :fill="pal.fill" :stroke="pal.stroke" stroke-width="2.5" stroke-dasharray="10 7" />
      <text :x="X + 18" :y="Y + H / 2 + 9" class="t-name" style="font-size: 24px">{{ name }}</text>
    </template>

    <!-- base de datos: cilindro -->
    <template v-else-if="kind === 'db'">
      <path
        :d="`M${X} ${Y + 14} v${H - 28} a${W / 2} 14 0 0 0 ${W} 0 v${-(H - 28)}`"
        :fill="pal.fill" :stroke="pal.stroke" stroke-width="3.5" />
      <ellipse :cx="cx" :cy="Y + 14" :rx="W / 2" ry="14" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3.5" />
      <text :x="cx" :y="Y + H / 2 + 18" text-anchor="middle" class="t-name">{{ name }}</text>
    </template>

    <!-- load balancer -->
    <template v-else-if="kind === 'lb'">
      <rect :x="X" :y="Y" :width="W" :height="H" :rx="H / 2" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3.5" />
      <path :d="`M${X + 22} ${Y + H / 2} h18 M${X + 40} ${Y + H / 2} l14 -14 M${X + 40} ${Y + H / 2} l14 14 M${X + 40} ${Y + H / 2} h16`" fill="none" :stroke="pal.stroke" stroke-width="3" stroke-linecap="round" />
      <text :x="X + 66" :y="Y + H / 2 + 8" class="t-name">{{ name }}</text>
    </template>

    <!-- LB-Cluster: réplicas apiladas con un load balancer adelante -->
    <template v-else-if="kind === 'cluster'">
      <rect :x="X + 16" :y="Y - 16" :width="W - 16" :height="H" rx="8" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3" opacity=".55" />
      <rect :x="X + 8" :y="Y - 8" :width="W - 16" :height="H" rx="8" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3" opacity=".8" />
      <rect :x="X" :y="Y" :width="W - 16" :height="H" rx="8" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3.5" />
      <circle :cx="X" :cy="Y + H / 2" r="17" fill="#fff" :stroke="pal.stroke" stroke-width="3" />
      <path :d="`M${X - 9} ${Y + H / 2} h6 l8 -7 M${X - 3} ${Y + H / 2} l8 7 M${X - 3} ${Y + H / 2} h11`" fill="none" :stroke="pal.stroke" stroke-width="2.5" stroke-linecap="round" />
      <text :x="X + (W - 16) / 2 + 8" :y="ty" text-anchor="middle" class="t-name">{{ name }}</text>
      <text v-if="sub" :x="X + (W - 16) / 2 + 8" :y="ty + 26" text-anchor="middle" class="t-mem" style="fill: #5a5557">{{ sub }}</text>
    </template>

    <!-- componente, sistema externo o cliente -->
    <template v-else>
      <rect :x="X" :y="Y" :width="W" :height="H" rx="8" :fill="pal.fill" :stroke="pal.stroke" stroke-width="3.5"
        :stroke-dasharray="kind === 'ext' ? '11 8' : undefined" />
      <g v-if="kind === 'app'" :transform="`translate(${X + W - 34} ${Y + 10})`">
        <rect x="6" y="0" width="20" height="24" fill="#fff" :stroke="pal.stroke" stroke-width="2" />
        <rect x="0" y="5" width="12" height="5" fill="#fff" :stroke="pal.stroke" stroke-width="2" />
        <rect x="0" y="14" width="12" height="5" fill="#fff" :stroke="pal.stroke" stroke-width="2" />
      </g>
      <g v-else-if="kind === 'client'" :transform="`translate(${X + W - 38} ${Y + 10})`">
        <rect x="0" y="0" width="28" height="19" rx="2" fill="#fff" :stroke="pal.stroke" stroke-width="2.2" />
        <path d="M10 24 h8 M14 19 v5" :stroke="pal.stroke" stroke-width="2.2" />
      </g>
      <text :x="kind === 'app' || kind === 'client' ? X + (W - 30) / 2 : cx" :y="ty" text-anchor="middle" class="t-name">{{ name }}</text>
      <text v-if="sub" :x="kind === 'app' || kind === 'client' ? X + (W - 30) / 2 : cx" :y="ty + 26" text-anchor="middle" class="t-mem" style="fill: #5a5557">{{ sub }}</text>
    </template>
  </g>
</template>
