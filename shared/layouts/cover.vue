<!-- Portada: papel con grilla que sube. Contenido a la izquierda (slot) y marca a la derecha.
     Los croquis van en el slot "croquis" para quedar detrás del contenido. -->
<template>
  <div class="slidev-layout cover layout-cover fondo-grilla">
    <slot name="croquis" />
    <div class="tx"><slot /></div>
    <div class="marca">UTN<span>.BA</span><small>DDSI · K3003</small></div>
  </div>
</template>
