---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Diseño por capas 2
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 4 · T6: Capa de servicios, operaciones entre capas, hexagonal y clean.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 300 150"><rect pathLength="1" x="10" y="10" width="120" height="44" rx="4"/><text x="26" y="40">Controller</text><path pathLength="1" d="M70 56 v34"/><path pathLength="1" d="M62 82 l8 10 8-10"/><rect pathLength="1" x="10" y="96" width="120" height="44" rx="4"/><text x="34" y="126">Service</text><path pathLength="1" d="M132 118 q60 0 80 -50"/><text x="170" y="40">¿quién coordina?</text></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 300 180"><path pathLength="1" d="M90 20 h120 l60 70 l-60 70 h-120 l-60 -70 Z"/><path pathLength="1" d="M120 60 h60 l30 30 l-30 30 h-60 l-30 -30 Z"/><text x="124" y="98">dominio</text><path pathLength="1" d="M30 90 h-26 M270 90 h26"/></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --diseno-por-capas-2<span class="cur"></span></div>

# Diseño por <span class="r">capas</span> 2

<div class="sub rv3">Capa de servicios, operaciones entre capas, hexagonal y clean</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Servicios</div><div class="h-q">La capa que coordina una operación.</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Operaciones</div><div class="h-q">Lectura, escritura y fuentes externas.</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Otras formas</div><div class="h-q">Hexagonal y clean.</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Cada dato se obtiene antes de usarlo.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 150"><rect pathLength="1" x="10" y="10" width="120" height="44" rx="4"/><text x="26" y="40">Controller</text><path pathLength="1" d="M70 56 v34"/><path pathLength="1" d="M62 82 l8 10 8-10"/><rect pathLength="1" x="10" y="96" width="120" height="44" rx="4"/><text x="34" y="126">Service</text><path pathLength="1" d="M132 118 q60 0 80 -50"/><text x="170" y="40">¿quién coordina?</text></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// capa de servicios</div>

# La capa que <span class="r">coordina</span>

<p class="q">Quién arma una operación completa, sin quitarle las reglas al dominio.</p>

---
layout: pregunta
---

<div class="kicker-mono">›// volvamos a la clase pasada</div>

# El controlador buscaba objetos, llamaba al dominio y guardaba. ¿Es su trabajo?

<div v-click class="resp rise">No del todo. El controlador <strong>traduce</strong> el pedido HTTP. Coordinar una operación completa es otra responsabilidad: la de la <strong>capa de servicios</strong>.</div>

---

# La capa de servicios

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 50px; margin-top: 10px">
  <ul style="line-height: 1.3">
    <li v-click class="rise"><strong>Orquesta</strong> las operaciones del dominio: combina operaciones simples en una tarea completa.</li>
    <li v-click class="rise">Usa los repositorios para conseguir y guardar los objetos del dominio.</li>
    <li v-click class="rise"><strong>No tiene reglas de negocio</strong>: esas siguen en el dominio.</li>
  </ul>
  <div v-click class="resp rise" style="align-self: center">Es una <strong>fachada</strong> sobre el dominio: un punto de entrada simple a cada operación del sistema.</div>
</div>

---

# El Data Mapper

<div style="display: grid; grid-template-columns: 560px 1fr; gap: 40px; align-items: center">
  <UmlCanvas :w="560" :h="330">
    <ClassBox x="0" y="0" :w="240" name="Reserva" :attrs="['- horario: Horario', '- jugador: Jugador']" />
    <ArqBox id="dm" x="300" y="130" :w="260" :h="80" name="Data Mapper" hl />
    <ArqBox id="db" kind="db" x="330" y="240" :w="200" :h="90" name="Base" />
    <Rel from="dm" to="Reserva" kind="dependency" fromSide="top" toSide="right" :toAt="0.5" :via="[[430, 60]]" />
    <Rel from="dm" to="db" kind="navigable" fromSide="bottom" toSide="top" />
  </UmlCanvas>
  <div style="line-height: 1.3">
    <p v-click class="rise"><strong>Traduce</strong> entre los objetos del dominio y las estructuras de la base.</p>
    <p v-click class="rise">El dominio queda <strong>independiente</strong> de los datos: no conoce tablas ni columnas.</p>
    <p v-click class="rise" style="color: var(--muted)">Los repositorios cumplen ese papel, y la capa de servicios los coordina.</p>
  </div>
</div>

---

# La arquitectura completa

<UmlCanvas :w="1136" :h="470">
  <ArqBox kind="layer" x="0" y="0" :w="1136" :h="80" name="Presentación" tone="blanco" />
  <ArqBox kind="layer" x="0" y="96" :w="1136" :h="80" name="Controladores" tone="blanco" />
  <ArqBox kind="layer" x="0" y="192" :w="1136" :h="80" name="Servicios" tone="blanco" />
  <ArqBox kind="layer" x="0" y="288" :w="1136" :h="80" name="Dominio" tone="blanco" />
  <ArqBox kind="layer" x="0" y="384" :w="1136" :h="80" name="Datos" tone="blanco" />
  <ArqBox v-click="1" id="ui" kind="client" x="420" y="12" :w="270" :h="56" name="Navegador o app" />
  <ArqBox v-click="2" id="ctrl" x="420" y="108" :w="270" :h="56" name="ReservaController" />
  <ArqBox v-click="3" id="svc" x="420" y="204" :w="270" :h="56" name="ReservaService" hl />
  <ArqBox v-click="4" id="dom" x="220" y="300" :w="270" :h="56" name="Agenda, Reserva" />
  <ArqBox v-click="5" id="rep" x="640" y="396" :w="270" :h="56" name="ReservaRepository" />
  <ArqBox v-click="5" id="db" kind="db" x="990" y="388" :w="110" :h="72" name="Base" />
  <Rel v-click="2" from="ui" to="ctrl" fromSide="bottom" toSide="top" kind="navigable" />
  <Rel v-click="3" from="ctrl" to="svc" fromSide="bottom" toSide="top" kind="navigable" />
  <Rel v-click="4" from="svc" to="dom" fromSide="bottom" toSide="top" :fromAt="0.2" :toAt="0.8" kind="navigable" />
  <Rel v-click="5" from="svc" to="rep" fromSide="bottom" toSide="top" :fromAt="0.8" :toAt="0.4" kind="navigable" />
  <Rel v-click="5" from="rep" to="db" kind="navigable" />
  <Rel v-click="6" from="rep" to="dom" fromSide="left" toSide="bottom" :toAt="0.85" kind="dependency" :via="[[450, 424]]" label="instancia" :labelDy="-4" />
</UmlCanvas>

<p v-click="6" class="small rise" style="margin-top: 2px">El repositorio crea objetos del dominio a partir de los datos: es el único lugar donde una capa de abajo «sube».</p>

---

# Quién hace qué

<table class="roles" style="margin-top: 6px">
  <tr v-click><td>Presentación</td><td>Atiende al usuario y envía las solicitudes a los controladores.</td></tr>
  <tr v-click><td>Controlador</td><td>Expone los endpoints y traduce los datos de entrada.</td></tr>
  <tr v-click><td>Servicio</td><td>Coordina la tarea: pide objetos a los repositorios y llama al dominio las veces que haga falta.</td></tr>
  <tr v-click><td>Dominio</td><td>Las funcionalidades y las reglas del negocio.</td></tr>
  <tr v-click><td>Repositorio</td><td>Consulta, crea y elimina registros en la base, y los traduce a objetos.</td></tr>
</table>

---
layout: error
---

<div class="kicker-mono">›// modelo anémico</div>

# Las reglas se mudaron al servicio

<div class="dos">
  <div>
    <Verdict />
    <div class="code-s">

```java
// ReservaService
for (Reserva r : delDia)
    if (r.getHora().equals(hora))
        throw new CanchaOcupada();
Reserva nueva = new Reserva();
nueva.setHora(hora);
```

</div>
    <p class="pie-txt">Reserva solo tiene getters y setters: el comportamiento está en el servicio.</p>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <div class="code-s">

```java
// ReservaService
Agenda agenda = new Agenda(cancha, delDia);
Reserva nueva = agenda.reservar(jug, hora);
reservas.save(nueva);
```

</div>
    <p class="pie-txt">El servicio coordina; la regla de la superposición vive en <strong>Agenda</strong>.</p>
  </div>
</div>

<!--
Con un modelo anémico se cambia el paradigma de objetos por uno procedural: es un error frecuente en el TPA y en los parciales.
-->

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 170"><rect pathLength="1" x="10" y="6" width="80" height="32" rx="4"/><rect pathLength="1" x="110" y="6" width="80" height="32" rx="4"/><rect pathLength="1" x="210" y="6" width="80" height="32" rx="4"/><path pathLength="1" d="M50 38 v128 M150 38 v128 M250 38 v128"/><path pathLength="1" d="M54 66 h92 M154 92 h92 M246 120 h-92 M146 146 h-92"/></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// operaciones</div>

# Lectura, escritura y <span class="r">fuentes externas</span>

<p class="q">Cómo se ve cada operación, capa por capa.</p>

---

# Lectura: ver las reservas de un jugador

<TpaTag nota="Así se piden las secuencias por capas" />

<SeqDiagram
  :w="1136" :rowH="56" :labelSize="21"
  :participants="[
    { id: 'j', label: 'Jugador', actor: true },
    { id: 'c', label: ':ReservaController', layer: 'presentación' },
    { id: 's', label: ':ReservaService', layer: 'servicio' },
    { id: 'r', label: ':ReservaRepository', layer: 'datos' },
  ]"
  :messages="[
    { from: 'j', to: 'c', text: 'GET /jugadores/7/reservas' },
    { from: 'c', to: 's', text: 'reservasDe(7)' },
    { from: 's', to: 'r', text: 'findByJugador(7)' },
    { from: 'r', to: 's', text: 'reservas', kind: 'return' },
    { from: 's', to: 'c', text: 'reservas', kind: 'return' },
    { from: 'c', to: 'j', text: '200 [ReservaDTO]', kind: 'return' },
  ]"
  :activations="[{ p: 'c', from: 0, to: 5 }, { p: 's', from: 1, to: 4 }, { p: 'r', from: 2, to: 3 }]"
/>

<!--
Remarcá las dos reglas de la diapositiva: arriba de cada participante, su capa; y ningún parámetro vacío.
-->

---

<div class="kicker-mono" style="margin-bottom: 0">›// escritura: reservar una cancha</div>

<div style="max-width: 1060px; margin: 0 auto">
<SeqDiagram
  :w="1136" :rowH="52" :labelSize="21"
  :participants="[
    { id: 'c', label: ':ReservaController', layer: 'presentación' },
    { id: 's', label: ':ReservaService', layer: 'servicio' },
    { id: 'rr', label: ':ReservaRepository', layer: 'datos' },
    { id: 'a', label: ':Agenda', layer: 'dominio' },
  ]"
  :messages="[
    { from: 'c', to: 's', text: 'reservar(7, 3, sáb 18 h)' },
    { from: 's', to: 'rr', text: 'findByCancha(3, sáb)' },
    { from: 'rr', to: 's', text: 'reservas', kind: 'return' },
    { from: 's', to: 'a', text: 'new(cancha, reservas)', kind: 'create' },
    { from: 's', to: 'a', text: 'reservar(jugador, sáb 18 h)' },
    { from: 'a', to: 's', text: 'reserva', kind: 'return' },
    { from: 's', to: 'rr', text: 'save(reserva)' },
    { from: 's', to: 'c', text: 'reserva', kind: 'return' },
  ]"
  :activations="[{ p: 's', from: 0, to: 7 }, { p: 'a', from: 4, to: 5 }]"
/>
</div>

<!--
Para simplificar no se dibujan los repositorios de Jugador y de Cancha: en un parcial, si se los usa, se los dibuja.
-->

---

# Acceso a un sistema externo

<div style="max-width: 1060px; margin: 0 auto">
<SeqDiagram
  :w="1136" :rowH="52" :labelSize="21"
  :participants="[
    { id: 's', label: ':ReservaService', layer: 'servicio' },
    { id: 'r', label: ':Reserva', layer: 'dominio' },
    { id: 'p', label: ':EmepePagosClient', layer: 'datos' },
    { id: 'e', label: 'EmepePagos', layer: 'externo' },
  ]"
  :messages="[
    { from: 's', to: 'r', text: 'cobrarSeña(medioDePago)' },
    { from: 'r', to: 'p', text: 'cobrar(medio, 5000)' },
    { from: 'p', to: 'e', text: 'POST /cobros' },
    { from: 'e', to: 'p', text: '201 aprobado', kind: 'return' },
    { from: 'p', to: 'r', text: 'aprobado', kind: 'return' },
    { from: 'r', to: 'r', text: 'marcarSeñada()' },
  ]"
  :activations="[{ p: 'r', from: 0, to: 5 }, { p: 'p', from: 1, to: 4 }]"
/>
</div>

<p v-click="7" class="small rise" style="color: var(--ink)">El dominio habla con una <strong>interfaz propia</strong>; el cliente la implementa y traduce a HTTP.</p>

---
layout: error
---

<div class="kicker-mono">›// error frecuente · pre-parcial 2026</div>

# El dato que nadie fue a buscar

<div class="dos">
  <div>
    <Verdict />
    <SeqDiagram
      :w="560" :rowH="62" :labelSize="20"
      :participants="[
        { id: 's', label: ':ReservaService' },
        { id: 'a', label: ':Agenda' },
      ]"
      :messages="[
        { from: 's', to: 'a', text: 'new(cancha, reservas)', kind: 'create' },
        { from: 's', to: 'a', text: 'reservar(jugador, horario)' },
      ]"
      :startClick="-100"
    />
    <p class="pie-txt"><code>reservas</code> aparece sin que nadie la consulte.</p>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <SeqDiagram
      :w="560" :rowH="62" :labelSize="20"
      :participants="[
        { id: 's', label: ':ReservaService' },
        { id: 'r', label: ':ReservaRepo' },
        { id: 'a', label: ':Agenda' },
      ]"
      :messages="[
        { from: 's', to: 'r', text: 'findByCancha(3, sáb)' },
        { from: 'r', to: 's', text: 'reservas', kind: 'return' },
        { from: 's', to: 'a', text: 'new(cancha, reservas)', kind: 'create' },
      ]"
      :startClick="-100"
    />
    <p class="pie-txt">Cada dato se obtiene <strong>antes</strong> de usarlo, de la capa que corresponde.</p>
  </div>
</div>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 180"><path pathLength="1" d="M90 20 h120 l60 70 l-60 70 h-120 l-60 -70 Z"/><path pathLength="1" d="M120 60 h60 l30 30 l-30 30 h-60 l-30 -30 Z"/><text x="124" y="98">dominio</text><path pathLength="1" d="M30 90 h-26 M270 90 h26"/></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// otras formas de separar</div>

# Hexagonal y <span class="r">clean</span>

<p class="q">La misma idea: el dominio en el centro.</p>

---

# Arquitectura hexagonal

<div style="display: grid; grid-template-columns: 600px 1fr; gap: 40px; align-items: center">
  <svg viewBox="0 0 600 440" class="uml">
    <polygon points="300,60 470,150 470,310 300,400 130,310 130,150" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
    <text x="300" y="225" text-anchor="middle" class="t-name">Dominio</text>
    <text x="300" y="252" text-anchor="middle" class="t-mem" style="fill:var(--muted)">y casos de uso</text>
    <g v-click="1">
      <rect x="116" y="200" width="28" height="56" fill="var(--paper)" stroke="var(--rojo)" stroke-width="2" />
      <rect x="456" y="200" width="28" height="56" fill="var(--paper)" stroke="var(--rojo)" stroke-width="2" />
    </g>
    <g v-click="2">
      <rect x="0" y="340" width="210" height="64" rx="8" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
      <text x="105" y="379" text-anchor="middle" class="t-mem" style="font-weight:700">Controlador REST</text>
      <path d="M110 340 L125 262" stroke="var(--ink)" stroke-width="2" />
      <rect x="390" y="340" width="210" height="64" rx="8" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
      <text x="495" y="379" text-anchor="middle" class="t-mem" style="font-weight:700">Repositorio SQL</text>
      <path d="M490 340 L475 262" stroke="var(--ink)" stroke-width="2" />
      <rect x="390" y="0" width="210" height="64" rx="8" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
      <text x="495" y="39" text-anchor="middle" class="t-mem" style="font-weight:700">Cliente de pagos</text>
      <path d="M490 64 L475 195" stroke="var(--ink)" stroke-width="2" />
    </g>
  </svg>
  <div style="line-height: 1.3">
    <p class="rise">Lo de <strong>adentro</strong> no conoce nada de lo de afuera.</p>
    <p v-click="1" class="rise"><strong>Puertos</strong> (en rojo): interfaces que define el dominio para hablar con el exterior.</p>
    <p v-click="2" class="rise"><strong>Adaptadores:</strong> convierten cada tecnología (HTTP, SQL, un servicio externo) en llamadas a esos puertos.</p>
    <p v-click="3" class="rise" style="color: var(--muted)">En los tests, un repositorio en memoria es otro adaptador del mismo puerto.</p>
  </div>
</div>

---

# Clean architecture

<div style="display: grid; grid-template-columns: 520px 1fr; gap: 50px; align-items: center">
  <svg viewBox="0 0 520 440" class="uml">
    <circle cx="260" cy="220" r="215" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
    <circle cx="260" cy="220" r="165" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
    <circle cx="260" cy="220" r="110" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
    <circle cx="260" cy="220" r="58" fill="var(--hl)" stroke="var(--rojo)" stroke-width="2" />
    <text x="260" y="228" text-anchor="middle" class="t-mem" style="font-weight:700">Entidades</text>
    <text x="260" y="146" text-anchor="middle" class="t-mem" style="font-weight:700">Casos de uso</text>
    <text x="260" y="90" text-anchor="middle" class="t-mem" style="font-weight:700">Adaptadores</text>
    <text x="260" y="38" text-anchor="middle" class="t-mem" style="font-weight:700">Frameworks y drivers</text>
    <g v-click="1">
      <path d="M456 220 H324" stroke="var(--rojo)" stroke-width="4" marker-end="url(#cl-a)" />
      <defs><marker id="cl-a" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="20" markerHeight="20" orient="auto" markerUnits="userSpaceOnUse"><path d="M2 2 L18 10 L2 18 Z" fill="var(--rojo)" /></marker></defs>
    </g>
  </svg>
  <div style="line-height: 1.3">
    <p class="rise">Círculos concéntricos: en el centro, las reglas más estables.</p>
    <p v-click="1" class="rise"><strong>Regla de dependencia:</strong> las dependencias del código apuntan siempre hacia adentro.</p>
    <p v-click="2" class="rise" style="color: var(--muted)">Hexagonal, clean y capas son perspectivas distintas del mismo problema: que el dominio no dependa de los detalles.</p>
  </div>
</div>

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">La <strong>capa de servicios</strong> coordina; las reglas siguen en el dominio.</li>
  <li v-click class="rise">Un servicio que decide todo deja un <strong>modelo anémico</strong>.</li>
  <li v-click class="rise">En una secuencia por capas, cada participante indica <strong>su capa</strong> y cada dato <strong>se obtiene antes</strong> de usarlo.</li>
  <li v-click class="rise">Hexagonal y clean ponen el <strong>dominio en el centro</strong> y la infraestructura afuera.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>Fowler, M. <em>Patterns of enterprise application architecture</em>. Addison-Wesley.</li>
  <li>Fowler, M. <em>Service layer</em> y <em>Anemic domain model</em>.</li>
  <li>Cockburn, A. <em>Hexagonal architecture (ports and adapters)</em>.</li>
  <li>Martin, R. C. <em>Clean architecture</em>. Prentice Hall.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">El servicio coordina; el dominio decide.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
