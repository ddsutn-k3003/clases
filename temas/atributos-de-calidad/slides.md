---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Atributos de calidad
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 3 · T5: Lo que se le exige a un sistema además de funcionar.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 320 180"><path pathLength="1" d="M160 20 v140 M110 166 h100 M40 50 h240"/><path pathLength="1" d="M40 50 l-30 60 h60 Z M280 50 l-30 60 h60 Z"/><text x="4" y="140">rápido</text><text x="232" y="140">barato</text><path pathLength="1" d="M150 14 l10 -10 10 10"/></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="20" width="300" height="120" rx="6"/><path pathLength="1" d="M30 56 h200 M30 86 h240 M30 116 h160"/><text x="200" y="128" class="t">≤ 2 s</text></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --atributos-de-calidad<span class="cur"></span></div>

# Atributos de <span class="r">calidad</span>

<div class="sub rv3">Lo que se le exige a un sistema además de funcionar</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Qué son</div><div class="h-q">Lo que guía el diseño además de la función.</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Siete atributos</div><div class="h-q">Cómo se mejora cada uno y cómo se verifica.</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Compromisos</div><div class="h-q">Por qué no se puede tener todo.</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Rápido no es un requisito: dos segundos sí.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="20" width="300" height="120" rx="6"/><path pathLength="1" d="M30 56 h200 M30 86 h240 M30 116 h160"/><text x="200" y="128" class="t">≤ 2 s</text></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// atributos de calidad</div>

# Lo que guía el <span class="r">diseño</span>

<p class="q">No alcanza con que funcione: ¿cómo tiene que funcionar?</p>

---
layout: frase
---

# Los atributos de calidad dicen <span class="r">cómo</span> tiene que comportarse un sistema, no <span class="r">qué</span> tiene que hacer.

<p class="bajada">Son requerimientos más allá de los funcionales, y orientan cada decisión de diseño.</p>

---

# Siete atributos

<div class="cards c4 tight" style="margin-top: 20px">
  <div v-click class="card rise"><span class="big">Confiabilidad</span>Funciona sin fallar.</div>
  <div v-click class="card rise"><span class="big">Usabilidad</span>Se aprende y se usa.</div>
  <div v-click class="card rise"><span class="big">Mantenibilidad</span>Se puede cambiar.</div>
  <div v-click class="card rise"><span class="big">Portabilidad</span>Se puede mover.</div>
  <div v-click class="card rise"><span class="big">Funcionalidad</span>Hace lo que se necesita.</div>
  <div v-click class="card rise"><span class="big">Eficiencia</span>Rinde con lo que tiene.</div>
  <div v-click class="card azul rise"><span class="big">Escalabilidad</span>Aguanta más carga.</div>
</div>

<!--
Los seis primeros son los de la norma ISO/IEC 9126, reemplazada hoy por la ISO/IEC 25010. La escalabilidad no figura en la 9126, pero es central para esta materia.
-->

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="20" width="300" height="120" rx="6"/><path pathLength="1" d="M30 56 h200 M30 86 h240 M30 116 h160"/><text x="200" y="128" class="t">≤ 2 s</text></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// siete atributos</div>

# Uno por <span class="r">uno</span>

<p class="q">Qué significa cada atributo, cómo se mejora y cómo se verifica.</p>

---

# Confiabilidad

<p class="lead">Funcionar de forma consistente y predecible, sin fallar, durante un tiempo y bajo ciertas condiciones.</p>

<div style="margin-top: 20px">
  <span v-click class="chip rise">Madurez</span><span v-click class="chip rise">Disponibilidad</span><span v-click class="chip rise">Tolerancia a fallos</span><span v-click class="chip rise">Recuperabilidad</span>
</div>

<div v-click class="resp rise" style="margin-top: 30px">Se mejora con <strong>redundancia</strong>: réplicas de los componentes críticos. Se paga en <strong>costo</strong> y <strong>complejidad</strong>.</div>

<!--
Ejemplos de tolerancia a fallos: monitorear y evitar puntos únicos de falla. La redundancia vuelve en Arquitecturas de software con el load balancer.
-->

---

# Usabilidad

<p class="lead">Ser aprendido, entendido y usado bajo ciertas condiciones.</p>

<div style="margin-top: 20px">
  <span v-click class="chip rise">Aprendizaje</span><span v-click class="chip rise">Operabilidad</span><span v-click class="chip rise">Atractivo</span><span v-click class="chip rise">Convenciones</span>
</div>

<div v-click class="resp rise" style="margin-top: 30px">La operabilidad depende del diseño: <strong>tiempos de respuesta</strong>, cantidad de pasos para una tarea, disponibilidad. Se mide con estudios con usuarios reales.</div>

---

# Mantenibilidad

<p class="lead">Ser modificado, corregido, adaptado o mejorado durante su vida útil.</p>

<div style="margin-top: 20px">
  <span v-click class="chip rise">Análisis</span><span v-click class="chip rise">Cambio</span><span v-click class="chip rise">Estabilidad</span><span v-click class="chip rise">Verificación</span>
</div>

<div v-click class="resp rise" style="margin-top: 30px">Se mejora con <strong>responsabilidades claras</strong> (como las capas), buena documentación y el modelo adecuado. Es el atributo que más trabajan los patrones.</div>

---

# Portabilidad

<p class="lead">Ser transferido de un ambiente a otro.</p>

<div style="margin-top: 20px">
  <span v-click class="chip rise">Adaptabilidad</span><span v-click class="chip rise">Instalación</span><span v-click class="chip rise">Coexistencia</span><span v-click class="chip rise">Reemplazo</span>
</div>

<div v-click class="resp rise" style="margin-top: 30px">Se mejora documentando las dependencias, sacando la configuración a archivos y usando <strong>contenedores</strong>.</div>

---

# Funcionalidad

<p class="lead">Proveer funciones que satisfagan las necesidades declaradas e implícitas.</p>

<div style="margin-top: 20px">
  <span v-click class="chip rise">Seguridad</span><span v-click class="chip rise">Adecuación</span><span v-click class="chip rise">Exactitud</span><span v-click class="chip rise">Interoperabilidad</span>
</div>

<div v-click class="resp rise" style="margin-top: 30px">La interoperabilidad depende de diseñar bien las <strong>interfaces de entrada y salida</strong> y de usar formatos estándar.</div>

---

# Eficiencia

<p class="lead">Dar un rendimiento adecuado en relación con los recursos que usa.</p>

<div style="margin-top: 18px">
  <span v-click class="chip rise">Uso del tiempo</span><span v-click class="chip rise">Uso de recursos</span>
</div>

<p v-click class="rise" style="margin-top: 30px">Para que se pueda verificar, se escribe como un <strong>escenario</strong>: una descripción, un estímulo y la respuesta esperada.</p>

---

# Un escenario se puede verificar

<table style="margin-top: 4px">
  <tr><th></th><th>Liquidación de sueldos</th><th>Venta de entradas</th></tr>
  <tr v-click><td><strong>Descripción</strong></td><td>Corre una vez por mes, en el ambiente de prueba.</td><td>En producción atiende X usuarios a la vez, con respuestas de 300 ms.</td></tr>
  <tr v-click><td><strong>Estímulo</strong></td><td>Se inicia con N empleados y M registros por empleado.</td><td>Se abre la venta de un evento grande: llegan 10 veces más pedidos.</td></tr>
  <tr v-click><td><strong>Respuesta</strong></td><td>Termina en menos de X horas y usa menos del Y % de la memoria.</td><td>Los primeros X/2 operan con 1 s de latencia; el resto recibe «intentá más tarde».</td></tr>
</table>

---
layout: pregunta
---

<div class="kicker-mono">›// ejercicio</div>

# «El sistema tiene que ser rápido». ¿Cómo se escribe para poder verificarlo?

<div v-click class="resp rise">Hay que decir <strong>qué operación</strong>, con <strong>qué carga</strong> y <strong>cuánto</strong> es rápido: «con 200 usuarios a la vez, buscar un producto responde en menos de 500 ms el 95 % de las veces».</div>

<!--
Pedí dos o tres propuestas en el pizarrón antes de revelar. Marcá qué le falta a cada una para ser verificable.
-->

---

# Escalabilidad

<p class="lead">Soportar una carga mayor a la proyectada, o rendir más, si se le agregan recursos.</p>

<div class="dos" style="margin-top: 24px">
  <div v-click class="rise">
    <h2>Si no escala</h2>
    <p>El rendimiento cae a niveles inaceptables, se rechazan pedidos o se pierde información.</p>
  </div>
  <div v-click class="rise">
    <h2>Qué se puede hacer</h2>
    <p>Más hardware (caro), estructuras de datos más livianas, otras bibliotecas… o cambiar la arquitectura.</p>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 26px">Cómo escalar una arquitectura es el tema de Arquitecturas de software.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 180"><path pathLength="1" d="M160 20 v140 M110 166 h100 M40 50 h240"/><path pathLength="1" d="M40 50 l-30 60 h60 Z M280 50 l-30 60 h60 Z"/><text x="4" y="140">rápido</text><text x="232" y="140">barato</text><path pathLength="1" d="M150 14 l10 -10 10 10"/></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// compromisos</div>

# Todo es un <span class="r">compromiso</span>

<p class="q">Mejorar un atributo suele empeorar otro.</p>

---
layout: frase
---

# No se puede tener todo: mejorar un atributo suele <span class="r">empeorar otro</span>.

<p class="bajada">Y no se exige lo mismo en todas partes: agregar algo al carrito tiene que ser instantáneo; un reporte que corre de noche puede tardar.</p>

---
layout: pregunta
---

<div class="kicker-mono">›// ¿qué priorizarías?</div>

# Tres sistemas, tres prioridades

<table style="margin-top: 6px">
  <tr><th>Sistema</th><th>Atributo que manda</th></tr>
  <tr><td>Un home banking</td><td v-click>Seguridad y confiabilidad</td></tr>
  <tr><td>Una red social en un evento mundial</td><td v-click>Escalabilidad y disponibilidad</td></tr>
  <tr><td>La liquidación mensual de sueldos</td><td v-click>Exactitud y eficiencia del proceso</td></tr>
</table>

<p v-click class="small rise" style="margin-top: 24px">No hay respuesta única: lo importante es <strong>justificar</strong> la prioridad.</p>

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">Los <strong>atributos de calidad</strong> dicen cómo tiene que comportarse el sistema, no qué hace.</li>
  <li v-click class="rise">Un atributo se escribe como <strong>escenario</strong> para poder verificarlo.</li>
  <li v-click class="rise">La <strong>escalabilidad</strong> no está en la norma, pero es central en la materia.</li>
  <li v-click class="rise">Todo diseño es un <strong>compromiso</strong>: se elige qué atributo priorizar.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>ISO/IEC 9126. <em>Software engineering: product quality</em>.</li>
  <li>ISO/IEC 25010. <em>Systems and software quality models</em>.</li>
  <li>Bass, L., Clements, P. y Kazman, R. <em>Software architecture in practice</em>. Addison-Wesley.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">Primero qué tiene que lograr, después cómo.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
