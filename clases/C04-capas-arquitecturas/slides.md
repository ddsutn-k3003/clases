---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: C04 - Diseño por capas 2 y arquitecturas de software
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 4: capa de servicios, operaciones por capas, hexagonal y clean; monolito, escalado y load balancer; práctica.
  Las simulaciones de load balancing están adaptadas del material de Gastón Prieto (https://github.com/gastonprieto/presentacion-load-balancer).
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

<div class="sig">&gt; ddsi --clase 04<span class="cur"></span></div>

# Diseño por capas 2 y arquitecturas de software

<div class="sub">La capa que coordina, y qué hacer cuando un servidor no alcanza</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Capas, parte 2</div><div class="h-q">Servicios, operaciones y otras formas de separar.</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Arquitecturas</div><div class="h-q">Monolito, escalado y load balancer, en vivo.</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Práctica</div><div class="h-q">Un pre-parcial en papel y desafíos en el simulador.</div></div>
</div>

---
layout: divisor
transition: slide-up
---

<div class="num-big">01</div>
<div class="kicker-mono">›// capas, parte 2</div>

# La capa que coordina

<p class="q">Quién arma una operación completa, sin quitarle las reglas al dominio.</p>

---
layout: pregunta
transition: zoom-soft
---

<div class="kicker-mono">›// volvamos a la clase pasada</div>

# El controlador buscaba objetos, llamaba al dominio y guardaba. ¿Es su trabajo?

<div v-click class="resp rise">No del todo. El controlador <strong>traduce</strong> el pedido HTTP. Coordinar una operación completa es otra responsabilidad: la de la <strong>capa de servicios</strong>.</div>

---

# La capa de servicios

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 50px; margin-top: 10px">
  <ul style="font-size: 30px; line-height: 1.3">
    <li v-click class="rise"><strong>Orquesta</strong> las operaciones del dominio: combina operaciones simples en una tarea completa.</li>
    <li v-click class="rise">Usa los repositorios para conseguir y guardar los objetos del dominio.</li>
    <li v-click class="rise"><strong>No tiene reglas de negocio</strong>: esas siguen en el dominio.</li>
  </ul>
  <div v-click class="resp rise" style="font-size: 29px; align-self: center">Es una <strong>fachada</strong> sobre el dominio: un punto de entrada simple a cada operación del sistema.</div>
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
  <div style="font-size: 30px; line-height: 1.3">
    <p v-click class="rise"><strong>Traduce</strong> entre los objetos del dominio y las estructuras de la base.</p>
    <p v-click class="rise">El dominio queda <strong>independiente</strong> de los datos: no conoce tablas ni columnas.</p>
    <p v-click class="rise" style="color: var(--muted); font-size: 27px">Los repositorios cumplen ese papel, y la capa de servicios los coordina.</p>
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

<table class="roles" style="margin-top: 6px; font-size: 25px">
  <tr v-click><td>Presentación</td><td>Atiende al usuario y envía las solicitudes a los controladores.</td></tr>
  <tr v-click><td>Controlador</td><td>Expone los endpoints y traduce los datos de entrada.</td></tr>
  <tr v-click><td>Servicio</td><td>Coordina la tarea: pide objetos a los repositorios y llama al dominio las veces que haga falta.</td></tr>
  <tr v-click><td>Dominio</td><td>Las funcionalidades y las reglas del negocio.</td></tr>
  <tr v-click><td>Repositorio</td><td>Consulta, crea y elimina registros en la base, y los traduce a objetos.</td></tr>
</table>

---
layout: error
transition: slide-left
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
layout: section
---

<div class="kicker">Operaciones en una aplicación web</div>

# Lectura, escritura y acceso a fuentes externas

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

# Acceso a una fuente externa desde el dominio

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

<p v-click="7" class="small rise" style="color: var(--ink)">El dominio habla con una <strong>interfaz propia</strong>; el cliente la implementa y traduce a HTTP. Es el Adapter de la clase 2.</p>

---
layout: error
transition: slide-left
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
layout: section
---

<div class="kicker">Otras formas de separar</div>

# Hexagonal y clean

---

# Arquitectura hexagonal

<div style="display: grid; grid-template-columns: 600px 1fr; gap: 40px; align-items: center">
  <svg viewBox="0 0 600 440" class="uml">
    <polygon points="300,60 470,150 470,310 300,400 130,310 130,150" fill="#fbe9eb" stroke="#7a1f2b" stroke-width="3.5" />
    <text x="300" y="225" text-anchor="middle" class="t-name">Dominio</text>
    <text x="300" y="252" text-anchor="middle" class="t-mem" style="fill:#5a5557">y casos de uso</text>
    <g v-click="1">
      <rect x="116" y="200" width="28" height="56" fill="#fff" stroke="#b4182d" stroke-width="3" />
      <rect x="456" y="200" width="28" height="56" fill="#fff" stroke="#b4182d" stroke-width="3" />
    </g>
    <g v-click="2">
      <rect x="0" y="340" width="210" height="64" rx="8" fill="#f1efef" stroke="#3b3b3f" stroke-width="3" />
      <text x="105" y="379" text-anchor="middle" class="t-mem" style="font-weight:700">Controlador REST</text>
      <path d="M110 340 L125 262" stroke="#3b3b3f" stroke-width="3" />
      <rect x="390" y="340" width="210" height="64" rx="8" fill="#f1efef" stroke="#3b3b3f" stroke-width="3" />
      <text x="495" y="379" text-anchor="middle" class="t-mem" style="font-weight:700">Repositorio SQL</text>
      <path d="M490 340 L475 262" stroke="#3b3b3f" stroke-width="3" />
      <rect x="390" y="0" width="210" height="64" rx="8" fill="#f1efef" stroke="#3b3b3f" stroke-width="3" />
      <text x="495" y="39" text-anchor="middle" class="t-mem" style="font-weight:700">Cliente de pagos</text>
      <path d="M490 64 L475 195" stroke="#3b3b3f" stroke-width="3" />
    </g>
  </svg>
  <div style="font-size: 29px; line-height: 1.3">
    <p class="rise">Lo de <strong>adentro</strong> no conoce nada de lo de afuera.</p>
    <p v-click="1" class="rise"><strong>Puertos</strong> (en rojo): interfaces que define el dominio para hablar con el exterior.</p>
    <p v-click="2" class="rise"><strong>Adaptadores:</strong> convierten cada tecnología (HTTP, SQL, un servicio externo) en llamadas a esos puertos.</p>
    <p v-click="3" class="rise" style="color: var(--muted); font-size: 26px">En los tests, un repositorio en memoria es otro adaptador del mismo puerto.</p>
  </div>
</div>

---

# Clean architecture

<div style="display: grid; grid-template-columns: 520px 1fr; gap: 50px; align-items: center">
  <svg viewBox="0 0 520 440" class="uml">
    <circle cx="260" cy="220" r="215" fill="#f1efef" stroke="#3b3b3f" stroke-width="3" />
    <circle cx="260" cy="220" r="165" fill="#e3eef8" stroke="#1f4e79" stroke-width="3" />
    <circle cx="260" cy="220" r="110" fill="#fbe9eb" stroke="#7a1f2b" stroke-width="3" />
    <circle cx="260" cy="220" r="58" fill="#f6cfd5" stroke="#b4182d" stroke-width="3.5" />
    <text x="260" y="228" text-anchor="middle" class="t-mem" style="font-weight:700; font-size: 19px">Entidades</text>
    <text x="260" y="146" text-anchor="middle" class="t-mem" style="font-weight:700; font-size: 19px">Casos de uso</text>
    <text x="260" y="90" text-anchor="middle" class="t-mem" style="font-weight:700; font-size: 19px">Adaptadores</text>
    <text x="260" y="38" text-anchor="middle" class="t-mem" style="font-weight:700; font-size: 19px">Frameworks y drivers</text>
    <g v-click="1">
      <path d="M456 220 H324" stroke="#b4182d" stroke-width="4" marker-end="url(#cl-a)" />
      <defs><marker id="cl-a" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="20" markerHeight="20" orient="auto" markerUnits="userSpaceOnUse"><path d="M2 2 L18 10 L2 18 Z" fill="#b4182d" /></marker></defs>
    </g>
  </svg>
  <div style="font-size: 30px; line-height: 1.3">
    <p class="rise">Círculos concéntricos: en el centro, las reglas más estables.</p>
    <p v-click="1" class="rise"><strong>Regla de dependencia:</strong> las dependencias del código apuntan siempre hacia adentro.</p>
    <p v-click="2" class="rise" style="color: var(--muted); font-size: 27px">Hexagonal, clean y capas son perspectivas distintas del mismo problema: que el dominio no dependa de los detalles.</p>
  </div>
</div>

---
layout: divisor
transition: slide-up
---

<div class="num-big">02</div>
<div class="kicker-mono">›// arquitecturas</div>

# Cuando un servidor no alcanza

<p class="q">Monolito, escalado y load balancer, con simulaciones en vivo.</p>

---
layout: frase
transition: zoom-soft
---

# La arquitectura es la <span class="r">estructura</span> del sistema: sus componentes, lo que muestran hacia afuera y cómo se relacionan.

---

# Los atributos eligen la arquitectura

<table style="font-size: 26px; margin-top: 6px">
  <tr><th></th><th>Sistema 1</th><th>Sistema 2</th><th>Sistema 3</th></tr>
  <tr><td><strong>Transacciones</strong></td><td>X</td><td>10 X</td><td>1000 X</td></tr>
  <tr><td><strong>Almacenamiento</strong></td><td>MB</td><td>GB</td><td>TB</td></tr>
  <tr><td><strong>Dónde corre</strong></td><td>Una Raspberry</td><td>Un servidor Linux</td><td>Un clúster</td></tr>
  <tr><td><strong>Tiempo de respuesta</strong></td><td>1 s</td><td>100 ms</td><td>Depende del cliente</td></tr>
</table>

<p v-click class="lead rise" style="margin-top: 26px">Con requerimientos distintos, cada uno necesita <span style="color: var(--rojo)">otra arquitectura</span>. Sistemas muy distintos con requerimientos parecidos pueden compartir la misma.</p>

---

# El monolito

<div style="display: grid; grid-template-columns: 620px 1fr; gap: 36px; align-items: center">
  <UmlCanvas :w="620" :h="360">
    <ArqBox id="nav" kind="client" x="0" y="40" :w="190" :h="74" name="Navegador" />
    <ArqBox id="otra" kind="ext" x="0" y="250" :w="190" :h="74" name="Otra app" />
    <ArqBox id="app" x="270" y="130" :w="190" :h="110" name="App" sub="monolítica" hl />
    <ArqBox id="db" kind="db" x="510" y="120" :w="110" :h="120" name="DB" />
    <Rel from="nav" to="app" kind="navigable" :toAt="0.3" />
    <Rel from="otra" to="app" kind="navigable" :toAt="0.75" />
    <Rel from="app" to="db" kind="navigable" />
  </UmlCanvas>
  <div>
    <p style="font-size: 29px">Toda la aplicación se desarrolla y se ejecuta como <strong>una sola unidad</strong>.</p>
    <p class="kicker-mono" style="margin-top: 18px">›// ¿qué pasa si…</p>
    <ul style="font-size: 27px; line-height: 1.3">
      <li v-click class="rise">…falla la app, o la base?</li>
      <li v-click class="rise">…hay que desplegar una versión nueva?</li>
      <li v-click class="rise">…los pedidos de los usuarios se demoran?</li>
      <li v-click class="rise">…la otra app consume muchos recursos?</li>
    </ul>
  </div>
</div>

<!--
No respondas todavía: cada pregunta se responde con una simulación en las diapositivas que siguen.
-->

---

# Cliente liviano, desacoplado o pesado

<div class="cards c3" style="margin-top: 18px">
  <div v-click class="card rise"><span class="big">Liviano</span>El servidor tiene casi toda la lógica y arma las vistas. Mantenible y seguro, pero el servidor es el cuello de botella.</div>
  <div v-click class="card rise"><span class="big">Desacoplado</span>Igual que el liviano, pero el front es un proyecto aparte que consume la API del backend.</div>
  <div v-click class="card gris rise"><span class="big">Pesado</span>La lógica se reparte entre cliente y servidor; el cliente también presenta los datos.</div>
</div>

<p v-click class="small rise" style="margin-top: 30px; color: var(--ink)">Separar el front del backend permite desplegarlos y escalarlos <strong>por separado</strong>.</p>

---

# Un solo nodo: el punto único de falla

<LbSim scene="spof">
  <p class="lead">Si ese servidor cae, <b>cae todo el sistema</b>.</p>
  <div class="actions">
    <button class="btn danger" data-act="kill">Tirar el servidor</button>
    <button class="btn" data-act="revive">Levantarlo</button>
  </div>
  <p v-click style="font-size: 21px">Con 99,9 % de disponibilidad, son casi <b>9 horas</b> sin servicio por año.</p>
  <div class="spacer"></div>
  <div class="box strip-box"><div class="label">Disponibilidad · últimos 40 s</div><div class="strip"></div></div>
  <div class="stats" data-fields="sent,ok,err"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Los puntos son pedidos: al volver se pintan verdes si salieron bien y rojos si fallaron.
Tirá el servidor y mirá la barra de disponibilidad. Preguntá cuánto le cuesta a una tienda una hora sin servicio.
-->

---

# Muchos pedidos: la saturación

<LbSim scene="saturation">
  <p class="lead">4 workers, 0,8 s por pedido: atiende como mucho <b>5 pedidos por segundo</b>.</p>
  <div class="box">
    <div class="label">Tráfico entrante</div>
    <div class="slider-row"><input type="range" min="1" max="20" step="1" value="2"><span class="rate-out">2 req/s</span></div>
    <div class="slider-row" style="margin-top: 4px; font-size: 16px; color: var(--muted)">Utilización <span class="util-out ok">40%</span><span style="flex: 1"></span><button class="btn ghost" data-act="reset" style="font-size: 15px; padding: 2px 8px">Reiniciar</button></div>
  </div>
  <div class="chart-box"><canvas class="chart"></canvas></div>
  <div class="stats"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Subí el tráfico de a poco: 3, 4, 5, 8. Cerca del 100 % la latencia no crece de a poco: se dispara, y con la cola llena aparecen los 503.
El servidor no está roto, está saturado. Preguntá qué harían para aguantar 20 pedidos por segundo.
-->

---

# Escalar verticalmente

<LbSim scene="vertical">
  <p class="lead">«Comprar una máquina <b>más grande</b>».</p>
  <div class="actions">
    <button class="btn primary" data-act="up">Escalar</button>
    <button class="btn ghost" data-act="reset">Reiniciar</button>
  </div>
  <div class="box">
    <div class="label">Tráfico entrante</div>
    <div class="slider-row"><input type="range" min="1" max="40" step="1" value="4"><span class="rate-out">4 req/s</span></div>
    <div class="slider-row" style="margin-top: 4px"><span class="srv-out"></span><span style="flex: 1"></span><span class="util-out ok">80%</span></div>
  </div>
  <div class="chart-box" style="height: 130px"><canvas class="cost-chart"></canvas></div>
  <div class="stats" data-fields="ok,err,p95"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Subí el tráfico a 12 y escalá: durante el reinicio todo falla, y la máquina vuelve más grande.
Mirá el gráfico: la capacidad crece cada vez menos y el costo se dispara, hasta el techo. Sigue siendo un solo nodo.
-->

---

# Escalar horizontalmente

<LbSim scene="idea">
  <p class="lead">Muchas máquinas iguales. El <b>load balancer</b> es la única entrada y reparte el tráfico.</p>
  <div class="actions">
    <button class="btn primary" data-act="add">+ Servidor</button>
    <button class="btn" data-act="remove">− Servidor</button>
    <button class="btn ghost" data-act="reset">Reiniciar</button>
  </div>
  <div class="box">
    <div class="label">Tráfico entrante</div>
    <div class="slider-row"><input type="range" min="1" max="40" step="1" value="3"><span class="rate-out">3 req/s</span></div>
    <div class="slider-row" style="margin-top: 4px"><span class="srv-out"></span><span style="flex: 1"></span><span class="util-out ok">60%</span></div>
  </div>
  <div class="chart-box" style="height: 120px"><canvas class="chart"></canvas></div>
  <div class="stats" data-fields="ok,err,p95"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Subí a 8 pedidos por segundo: un nodo se satura. Agregá servidores. Preguntá cuántos hacen falta para 20.
Requisito clave: los servidores tienen que ser intercambiables (lo vemos con las sesiones).
-->

---

# Vertical u horizontal

<table style="font-size: 27px; margin-top: 8px">
  <tr><th></th><th>Vertical</th><th>Horizontal</th></tr>
  <tr v-click><td><strong>Tolerancia a fallos</strong></td><td>Sigue habiendo un solo nodo.</td><td>Si cae uno, atienden los otros.</td></tr>
  <tr v-click><td><strong>Mantenibilidad</strong></td><td>Nada cambia en la arquitectura.</td><td>Más piezas: load balancer, nodos iguales, estado compartido.</td></tr>
  <tr v-click><td><strong>Costo de escalar</strong></td><td>Crece más rápido que la capacidad, y tiene techo.</td><td>Se agrega de a un nodo, sin techo práctico.</td></tr>
</table>

<p v-click class="small rise" style="margin-top: 24px; color: var(--ink)">Escalar verticalmente no está mal: es lo primero y lo más simple. El problema es <strong>depender solo</strong> de eso.</p>

---

# Dos formas de escalar horizontalmente

<div class="dos" style="margin-top: 4px">
  <div v-click class="rise">
    <h2>Ruteo</h2>
    <UmlCanvas :w="540" :h="250">
      <ArqBox id="c" kind="client" x="0" y="85" :w="150" :h="70" name="Clientes" />
      <ArqBox id="r" x="190" y="85" :w="120" :h="70" name="Ruteo" tone="gris" />
      <ArqBox id="a1" x="370" y="0" :w="170" :h="64" name="App A–M" />
      <ArqBox id="a2" x="370" y="176" :w="170" :h="64" name="App N–Z" />
      <Rel from="c" to="r" kind="navigable" />
      <Rel from="r" to="a1" kind="navigable" />
      <Rel from="r" to="a2" kind="navigable" />
    </UmlCanvas>
    <p style="font-size: 25px">Cada pedido va a un nodo según un criterio: el cliente, el tipo de usuario, la funcionalidad.</p>
  </div>
  <div v-click class="rise">
    <h2>Replicación</h2>
    <UmlCanvas :w="540" :h="250">
      <ArqBox id="c2" kind="client" x="0" y="85" :w="150" :h="70" name="Clientes" />
      <ArqBox id="lb" kind="lb" x="180" y="85" :w="140" :h="70" name="LB" />
      <ArqBox id="b1" x="390" y="0" :w="150" :h="60" name="App" />
      <ArqBox id="b2" x="390" y="90" :w="150" :h="60" name="App" />
      <ArqBox id="b3" x="390" y="180" :w="150" :h="60" name="App" />
      <Rel from="c2" to="lb" kind="navigable" />
      <Rel from="lb" to="b1" kind="navigable" />
      <Rel from="lb" to="b2" kind="navigable" />
      <Rel from="lb" to="b3" kind="navigable" />
    </UmlCanvas>
    <p style="font-size: 25px">Copias iguales de la misma app. Requiere un <strong>load balancer</strong>.</p>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 4px; color: var(--ink)">En los dos casos: si el cuello de botella es la base, <strong>no se soluciona</strong>.</p>

---

# Cómo elige el load balancer

<LbSim scene="lc" hint="punto grande = pedido pesado (8 veces más lento)">
  <p class="lead">Round Robin reparte por turnos. Least Connections elige al que tiene <b>menos conexiones activas</b>.</p>
  <div class="seg" data-group="algo">
    <button data-v="rr" class="active">Round Robin</button>
    <button data-v="lc">Least Connections</button>
  </div>
  <div class="chart-box"><canvas class="chart"></canvas></div>
  <div class="stats"></div>
  <p v-click style="font-size: 20px; color: var(--muted)">También existe <b>Source</b> (por IP de origen): el mismo cliente cae siempre en el mismo nodo.</p>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Dejá correr Round Robin: cuando dos pedidos pesados caen en el mismo servidor se forma cola mientras otros están libres.
Pasá a Least Connections y compará la latencia p95: el 95 % de los pedidos tarda menos que ese valor.
-->

---

# Resiliencia: health checks

<LbSim scene="health" hint="clic en un servidor para tirarlo o levantarlo">
  <p class="lead">El LB consulta <code>GET /health</code> a cada nodo. Si falla varias veces seguidas, <b>lo saca de la rotación</b>.</p>
  <div class="seg" data-group="hc">
    <button data-v="off" class="active">Sin health checks</button>
    <button data-v="on">Con health checks</button>
  </div>
  <div class="actions"><button class="btn ghost" data-act="revive">Levantar todos</button></div>
  <div class="spacer"></div>
  <div class="box strip-box"><div class="label">Disponibilidad · últimos 40 s</div><div class="strip"></div></div>
  <div class="stats" data-fields="sent,ok,err"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Sin health checks, tirá S2: un tercio de los pedidos falla para siempre, porque el LB no se entera.
Con health checks, tirá S2 otra vez: tras dos chequeos fallidos lo saca y el tráfico se reparte entre los otros. Cuando vuelve, lo reincorpora.
-->

---

# ¿Dónde vive la sesión?

<LbSim scene="sessions" hint="● = sesión guardada · clic en un servidor para tirarlo">
  <div class="seg" data-group="mode">
    <button data-v="local" class="active">En memoria</button>
    <button data-v="sticky">Sticky</button>
    <button data-v="shared">Compartida</button>
  </div>
  <div data-mode="local"><p class="mode-text">Cada servidor guarda la sesión en <b>su memoria</b>. El próximo pedido cae en otro nodo que no conoce al usuario: <code>401</code>.</p></div>
  <div data-mode="sticky"><p class="mode-text"><b>Sticky sessions:</b> el LB manda siempre al mismo cliente al mismo nodo. Si ese nodo cae, se pierden sus sesiones.</p></div>
  <div data-mode="shared"><p class="mode-text">Servidores <b>sin estado</b>: la sesión vive en un almacenamiento compartido. Cualquier nodo atiende a cualquier usuario.</p></div>
  <div class="spacer"></div>
  <div class="stats" data-fields="sent,ok,err"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Conclusión: para escalar horizontalmente, los servidores tienen que ser stateless. El almacenamiento compartido pasa a ser una dependencia crítica.
-->

---

# ¿Y si se cae el load balancer?

<LbSim scene="lbha">
  <div class="seg" data-group="mode">
    <button data-v="single">Un LB</button>
    <button data-v="ha" class="active">Activo y pasivo</button>
  </div>
  <div class="actions">
    <button class="btn danger" data-act="kill">Tirar el LB activo</button>
    <button class="btn ghost" data-act="reset">Reiniciar</button>
  </div>
  <p style="font-size: 21px">Dos LB comparten una <b>IP virtual</b>. Si el pasivo deja de recibir los latidos del activo, toma la IP: <b>failover</b>.</p>
  <div class="spacer"></div>
  <div class="box strip-box"><div class="label">Disponibilidad · últimos 40 s</div><div class="strip"></div></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Con un solo LB, tiralo: aunque haya tres servidores sanos, no entra nada. Resolvimos un punto único de falla y creamos otro.
En la nube, el load balancer administrado ya viene redundante.
-->

---

# El cuello de botella se mueve

<LbSim scene="dbneck">
  <p class="lead">Escalamos la app… pero todos los nodos usan <b>la misma base</b>.</p>
  <div class="seg" data-group="db">
    <button data-v="single" class="active">Una base</button>
    <button data-v="cache">Con caché</button>
  </div>
  <div class="actions">
    <button class="btn" data-act="add">+ Servidor</button>
    <button class="btn" data-act="remove">− Servidor</button>
    <button class="btn ghost" data-act="reset">Reiniciar</button>
  </div>
  <div class="box">
    <div class="label">Tráfico entrante</div>
    <div class="slider-row"><input type="range" min="1" max="30" step="1" value="4"><span class="rate-out">4 req/s</span></div>
    <div class="cap-out"></div>
  </div>
  <div class="stats" data-fields="ok,err,p95"></div>
</LbSim>

<div class="credito">Simulación adaptada de <a href="https://github.com/gastonprieto/presentacion-load-balancer" target="_blank">Gastón Prieto</a></div>

<!--
Subí a 15 pedidos por segundo y agregá servidores: no mejora, porque la cola se forma en la base.
La caché se ve en la clase de Cloud Computing; las bases distribuidas, en Persistencia No Relacional.
-->

---

# En la cursada: el LB-Cluster

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: center; margin-top: 10px">
  <div>
    <UmlCanvas :w="520" :h="230">
      <ArqBox id="l" kind="lb" x="0" y="80" :w="150" :h="70" name="LB" />
      <ArqBox id="x1" x="250" y="0" :w="200" :h="60" name="App" />
      <ArqBox id="x2" x="250" y="85" :w="200" :h="60" name="App" />
      <ArqBox id="x3" x="250" y="170" :w="200" :h="60" name="App" />
      <Rel from="l" to="x1" kind="navigable" />
      <Rel from="l" to="x2" kind="navigable" />
      <Rel from="l" to="x3" kind="navigable" />
    </UmlCanvas>
  </div>
  <div v-click class="rise">
    <UmlCanvas :w="520" :h="230">
      <ArqBox kind="cluster" x="40" y="70" :w="380" :h="100" name="App" sub="LB-Cluster" hl />
    </UmlCanvas>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 18px; color: var(--ink)">Para simplificar los diagramas, un <strong>LB-Cluster</strong> representa N nodos con el mismo componente y un load balancer que reparte los pedidos.<TpaTag /></p>

---

# Especializar

<div style="display: grid; grid-template-columns: 640px 1fr; gap: 36px; align-items: center">
  <UmlCanvas :w="640" :h="330">
    <ArqBox id="u" kind="client" x="0" y="20" :w="170" :h="70" name="Jugadores" />
    <ArqBox id="ad" kind="client" x="0" y="230" :w="170" :h="70" name="Admin" />
    <ArqBox id="cu" kind="cluster" x="250" y="20" :w="230" :h="76" name="App jugadores" />
    <ArqBox id="ca" kind="cluster" x="250" y="230" :w="230" :h="76" name="App admin" />
    <ArqBox id="dbx" kind="db" x="540" y="110" :w="100" :h="120" name="DB" />
    <Rel from="u" to="cu" kind="navigable" />
    <Rel from="ad" to="ca" kind="navigable" />
    <Rel from="cu" to="dbx" kind="navigable" />
    <Rel from="ca" to="dbx" kind="navigable" />
  </UmlCanvas>
  <div style="font-size: 29px; line-height: 1.3">
    <p v-click class="rise">Se replican componentes y se dirige el tráfico <strong>según el tipo de usuario</strong>.</p>
    <p v-click class="rise">Cada uno escala por su cuenta: un pico de reportes ya no frena a los jugadores.</p>
  </div>
</div>

---

# Resiliencia: lo básico

<div class="cards c4 tight" style="margin-top: 20px">
  <div v-click class="card rise"><span class="big">Timeout</span>No esperar para siempre a un sistema que no responde.</div>
  <div v-click class="card rise"><span class="big">Reintento</span>Volver a intentar lo que falló por algo pasajero.</div>
  <div v-click class="card rise"><span class="big">Rate limit</span>Limitar cuántos pedidos se aceptan por segundo.</div>
  <div v-click class="card rise"><span class="big">Failover</span>Pasar a una réplica cuando la principal cae.</div>
</div>

<p v-click class="small rise" style="margin-top: 30px">El escalado no es infinito ni instantáneo, y los sistemas externos fallan: hay que diseñar para eso. Se profundiza en integración sincrónica.</p>

---

# Para llevarse

<ul style="font-size: 31px; line-height: 1.35; margin-top: 12px">
  <li v-click class="rise">La <strong>capa de servicios</strong> coordina; las reglas siguen en el dominio.</li>
  <li v-click class="rise">En una secuencia por capas, cada participante indica <strong>su capa</strong> y cada dato <strong>se obtiene antes</strong> de usarlo.</li>
  <li v-click class="rise">Un solo nodo es un <strong>punto único de falla</strong> y tiene techo.</li>
  <li v-click class="rise">El escalado horizontal necesita un <strong>load balancer</strong> y nodos <strong>sin estado</strong>, y mueve el cuello de botella.</li>
</ul>

---
layout: divisor
transition: slide-up
---

<div class="num-big">03</div>
<div class="kicker-mono">›// práctica</div>

# Manos a la obra

<p class="q">Como en el pre-parcial: arquitectura, secuencia y errores. Después, a probarlo.</p>

---

# ReservaCancha

<p class="lead" style="margin-top: 6px">Una aplicación web para reservar canchas de pádel en un club.</p>

<ul style="font-size: 29px; line-height: 1.35; margin-top: 16px">
  <li v-click class="rise">Los <strong>jugadores</strong> consultan canchas y horarios, y reservan pagando una seña con <strong>EmepePagos</strong>, un sistema externo.</li>
  <li v-click class="rise">La <strong>administración</strong> del club saca reportes de ocupación y facturación.</li>
  <li v-click class="rise">Hoy todo corre en <strong>una sola aplicación</strong> con una base de datos.</li>
</ul>

<p v-click class="small rise" style="margin-top: 24px">El enunciado completo y la resolución están en el PDF de la práctica.</p>

---

# Ejercicio 1 · Arquitectura

<p style="font-size: 29px; line-height: 1.3; margin-top: 4px">Los domingos a las 18 h se habilitan las reservas de la semana. A esa hora la aplicación se vuelve lenta y algunos jugadores reciben errores. En paralelo, la administración genera sus reportes.</p>

<div style="font-size: 29px; line-height: 1.3; margin-top: 18px">
  <p v-click class="rise"><span class="nb">A</span>¿Cuál puede ser el problema? Planteá <strong>dos hipótesis</strong> y cómo verificarías cada una.</p>
  <p v-click class="rise"><span class="nb">B</span>¿Qué cambio de arquitectura visto en clase lo resolvería? <strong>Diagramalo</strong> y justificá por qué sirve.</p>
</div>

<!--
Dales 15 minutos en papel. Después se prueban las ideas en el simulador, con los tres desafíos.
-->

---

# Probalo en el simulador

<div class="desafios">
  <a v-click class="desafio rise" href="https://nodarium.shichi.app/play#g=N4KABGBEBuCmBOBnAlgewHaQFxgIwBpwoBzeAQwAcALbMUCCSdVAE1kVoG0iG6feoyFrUgArAK7EyLVPHaRCAhpAAuATwqwRAYwA2yWOhUL+vSBVQoVaTDnpLlAD1oAGRQ8ZrXphgF93SpDaGABmyMS09h5MZAC2WjiQAFKS0rLyAQ6Q4hS0KvDisJmBANbI6MKJcgCOhYjGxQKQ5CoJYADMjWaxyM443B68UYOM0GS6hSIA9HKICGMcXVkA7rDhVMY47T5K-jsCwyMw45OJU9pk6NpUZIv7gavrm2AArPd+7wC6S4xzFQDCqHERloBHekAARuIkCoAMrIABebQATG5weI5khQT8oGRxCoaIldKhiOVIPtfD49kpDsohCJpD10Mh6uRtDYTNF1JodPpDA19uZLMhrBhIuC+mA0UcvDhcKiKUsgqFwuKjug4m1IABBFhMln5MjsgDPmBx2VyOHyhXNZQqIhqdQFRxabTBRx6koGIz4PuUYwmWpmsAs8Fadz9jEexA2oPeEEpI2+4L+LEBwOe7sGkOh9XhSNoqPNGIQHDl5rxBJExNJmApVMatMY9MSlAoAFpZvMjZdrmROVluVrMdBkNotEqLFYOXYJYWXtLs7KpYrBcF0GEIrP1ZqRNqKBQwAAldjd-69m4D6I5PIFIrgijwVDjxAodDEAAqyHitAXi+iFwUEaIrLgALOatSwIUACyZCSrg-5ZLErBakB5C6LosC6FeWQQrANyjrIIjkh4iYCNSByCi2UAsBCnanvACw4WYQ4iCwZAqGQEK3BOgpTiKM6+tmkp-uay4uKuAEqluQnRBqP6JAAIgAQseDFMba5SVFAci6BxNjjMxTQ3lad7mo+z7sG+n7fm6LiIYEgHAeotAABwQYUMFwaCEmkVS-DJmYsAsMQ8j9D4TaCNpYipDIsztm29Ejj2VyXkqiBAvA44iBIUhxRkgqcfAoXPJAiVdoxKV9iR5GNlR0WMuUBpsjYCUHkl3YXKl-bpZl2WtnqTWssBYpKkVJUMu1FVjF11UNhF9WTR201VTc7a0R1lURlkGXQv1uJTepq09YVZDFbApUbStHD+bwnxEJSvhAA" target="_blank">
    <span class="d-n">Desafío 1</span><span class="d-t">El monolito</span>
    <span class="d-q">Subí la tasa de Administración a 4. ¿Qué les pasa a los jugadores? ¿Dónde se forma la cola?</span>
  </a>
  <a v-click class="desafio rise" href="https://nodarium.shichi.app/play#g=N4KABGBEBuCmBOBnAlgewHaQFxgIwBpwoBzeAQwAcALbMUCCSdVAE1kVoG0iG6feoyFrUgArAK7EyLVPHaRCAhpAAuATwqwRAYwA2yWOhUL+vSBVQoVaTDnpLlAD1oAGRQ8ZrXphgF93SpDaGABmyMS09h5MZAC2WjiQAFKS0rLyAQ6Q4hS0KvDisJmBANbI6MKJcgCOhYjGxQKQ5CoJYAAcjWaxyM443B68UYOM0GS6hSIA9HKICGMcXVkA7rDhVMY4AMw+Sv67AsMjMOOTiVPaZOjaVGSLB4Gr65tgAKwPfh8AukuMcxUAYVQ4iMtAIH0gACNxEgVABlZAALzaACY3BDxHMkGDflAyOIVDRErpUMRypADr4fPslEdlEIRLpISZoupNIzUNIALSQ8ZXbQIFlZCxWGyRCF9MAo17o45eHAuSlLIKhcLi47oOJtSAAGQAQkLojk8gUihDxsRZMhCbERPBgRUufbIeTcZAqLBxoSAR7tCUODgQuM5m76sg-fKwEHdHNKdTGnTGAzEpQKFzcIammztVjoOGtMqRdaxXYJbQZbLBpBI4qPDSssF0GEIqWNVqRABBCgUPCZwLGnD5Qpuij2gWIFDoYgAFWQ8XLLkr0UuFDI2mtkYALG7arBCgBZMiS3BLrKxVja1fkXS6WC6PtNSGwW552QiCl1+M+ROCSp47tciiD6MNmIi5vmwFQEW1gYOqVaShWbqRrgaJKgcKpNmqrZVpq86JF2PZAW6A5gEOZrHKOqDjpOM5zm0iEQiua4brQ24QruB5HmCp6BOebAiFe4y3vebpPi+aDwO+cZ7Am6HJv+aZbJBqgaDm8wQYWljFrB2HRAhi5IbQKKbrWDj1oEjbNnB0S4dqBFgEpxG5IOpojmO7A0bOeFvAZjGUMx6isTuhSccePFNHxl5kNewmQYwYlkK+kmJB+ZlfrScl-pALCQk67DzHcymgYkLBkCoZC8nMynQSWfDHJKADsMqGQqaHLqqLZ1Th7aJAAInqYAAEr5fACxxVAZQVHad5lTY4zjdkzmka5EKUdR5S0d5uDNX5q7roFOAosFe6wIeYXSQIVK8D8-CQLALDEPI-TfplIgSFIMizFyTLKYgwLwAKb2pJ9GToeV8CPS8kA-elhyvcSuWpumv3-YDCNFdFkMiEjGaw0M8NQEyXJI0R6F-TCaOE8yyrg1jKYAUBeMMD+kDydDiMAY5ZOo9qP005jsBQ0jSlMxALNszjXI5XluaFcq5MA9qOMYxDgsiNLswFRwotdYEEsM1LuWa6NcvcxTSsMyrdNQBrI1jTr4tZcLhsy1rKPm9jnNW2rJVG3bhXUvwXxEFSvhAA" target="_blank">
    <span class="d-n">Desafío 2</span><span class="d-t">LB-Cluster</span>
    <span class="d-q">Apagá App 2 con y sin health checks. Después subí la tasa hasta que algo se sature: ¿qué?</span>
  </a>
  <a v-click class="desafio rise" href="https://nodarium.shichi.app/play#g=N4KABGBEBuCmBOBnAlgewHaQFxgIwBpwoBzeAQwAcALbMUCCSdVAE1kVoG0iG6feoyFrUgArAK7EyLVPHaRCAhpAAuATwqwRAYwA2yWOhUL+vSBVQoVaTDnpLlAD1oAGRQ8ZrXphgF93SpDaGABmyMS09h5MZAC2WjiQAFKS0rLyAQ6Q4hS0KvDisJmBANbI6MKJcgCOhYjGxQKQ5CoJYABsjWaxyM443B68UYOM0GS6hSIA9JQUU3KICGMcXVkA7rDhVMY4AMw+Sv4HAsMjMOOTiTMUc9pk6NpUZCvHgRtbO2AArK9+vwC6q0YiwqAGFUOIjLQCL9IAAjcRIFQAZWQAC82gAmNyw8SLJDQoFQMjiFQ0RK6VDEcqQY6+HxHJSnZRCETSHroZD1cjaGwmaLqTQ6fSGBrHcyWZDWDCRWF9MA4s5eHC4bF01ZBULhWVndBxNqQACCLA5XPyZF5AGfMETsrkcPlCrayhURDU6mKzi02jCzj15QMRnwg8oxhMDTMTeV5rALPBWi8Q4x3sRttDfhB6SNAbCQSxwZDPr7BvDEfVURjaNjbXiEBwVbaSWSRJTqZg6QzGszGKzEoYCio0vB+VlBQa5HAkLAALQUeCoRxeDUWKx8uxyqtfRUl5UK9Xi4LoMIRde6-UiACi6AHQ5H0RyeQKRVhTfJUGY6C0tu9ABlkD1Pm3aI7keA1UBCEI7yyKgpQAJTIVpXAAOgADltO4KAtKVdy3W0VBUXRXHQi0qFgMg4V0WAAAUEKoeswEDM4pnqBDkG0Wlsw7Q4u3FXtiRuacJCkGQFigswxxEfFoDYr9xRXKU12DEt5S3ICsl3Fx92ArUTyU6I9XiERDRuMAhKHDJcXtMBHWfM451QbR2BQdBiAAFX-NpVOIzDeXUWhOlhWpYEKABZMh5VwNTAliVgDUw8hdEowjbThWAnmk2QRA4hwswERkTl4yp+Ioad2XKM0eT5DUJMSKSZLE5R5OlWw9KyFSXCippd1VTSPHywJD2PHUSwMg1jIoMAys5bksOtBqzAfB0n1tezHMQZy3I86EvNhDCsL8nBMVtILQvC6FOu6WKRHi8Ykvm5RUvStBh0SbLDk7Hxu0EIrIBYOFpwWJZnnu1QNANFgEPI55ZOiJrFK+xh5QAdlw2ENK0rJBu1U8RvPRIABEACEwFg9ggcTEsXR+uRdFYjBxnuxhFus5bYVWpzyk2wyVQ67z9t3NDAsKU6It6nKGX4HMzFgFhiHkfpPsKkQzJE9hp37Ulbw1RAIXgRzldSVWKcCQd4Dlz5IA1wcRLevweOiPjICmiqsIwdXr01m3td1-XEmdmbeRlaqyDN2ALat28PqZJW+w963ZFKgSVfSY2mh1xFfagCOvfFU3zbZJPDZTkGCko4boip67aKouQwmcW0w0uKBrlyLi8vtrJHezhPZlKqNpvNQObXFdO9YNbvh2D0OLd7-3B6q8VS7aBGoErxJMLJGvYDrxmoEbiMptt3hcuPjvAkd3vk4Wac-oBsn4GWEHR8zp3C+E4up-zxJb8Bh-gajgqDsfqz37i7IeN9-q-0ft7DOBoQGmgDgvAUIcv5QB-vfR+EteD-CIPSXwQA" target="_blank">
    <span class="d-n">Desafío 3</span><span class="d-t">Especializar</span>
    <span class="d-q">Subí la tasa de Administración. ¿Afecta a los jugadores? Comparalo con el desafío 1.</span>
  </a>
</div>

<p v-click class="small rise" style="margin-top: 20px; color: var(--ink)">Antes de tocar nada, escribí qué esperás que pase. Después, explicá la diferencia con lo que viste usando <strong>atributos de calidad</strong>.</p>

<div class="credito">Simulador: <a href="https://nodarium.shichi.app" target="_blank">Nodarium</a>, de Gastón Prieto</div>

<!--
Cada tarjeta abre el escenario armado en Nodarium. Se puede hacer en grupos de a dos.
Al cerrar, pedí a un grupo por desafío que cuente qué vio.
-->

---

# Ejercicio 2 · Secuencia por capas

<p style="font-size: 29px; line-height: 1.3; margin-top: 4px"><strong>Reservar cancha.</strong> El jugador elige cancha y horario. Se verifica que la cancha esté libre en ese horario, se cobra la seña con EmepePagos y se registra la reserva.</p>

<ul style="font-size: 28px; line-height: 1.3; margin-top: 18px">
  <li v-click class="rise">Diagrama de secuencia <strong>de alto nivel</strong>: no hace falta modelar todos los mensajes del dominio.</li>
  <li v-click class="rise">Tienen que aparecer los elementos de la arquitectura en capas, indicando <strong>a qué capa pertenece</strong> cada uno.</li>
  <li v-click class="rise">Ningún parámetro vacío y ningún dato que salga de la nada.</li>
</ul>

---
transition: slide-left
---

<div class="kicker-mono" style="margin-bottom: 0">›// ejercicio 2 · una resolución posible</div>

<div style="max-width: 940px; margin: 0 auto">
<SeqDiagram
  :w="1136" :rowH="42" :labelSize="20"
  :participants="[
    { id: 'c', label: ':ReservaController', layer: 'presentación' },
    { id: 's', label: ':ReservaService', layer: 'servicio' },
    { id: 'r', label: ':ReservaRepository', layer: 'datos' },
    { id: 'a', label: ':Agenda', layer: 'dominio' },
    { id: 'p', label: ':EmepePagosClient', layer: 'datos' },
  ]"
  :messages="[
    { from: 'c', to: 's', text: 'reservar(7, 3, sáb 18 h)' },
    { from: 's', to: 'r', text: 'findByCancha(3, sáb)' },
    { from: 'r', to: 's', text: 'reservas', kind: 'return' },
    { from: 's', to: 'a', text: 'new(cancha, reservas)', kind: 'create' },
    { from: 's', to: 'a', text: 'reservar(jugador, sáb 18 h)' },
    { from: 'a', to: 's', text: 'reserva', kind: 'return' },
    { from: 's', to: 'p', text: 'cobrar(medio, 5000)' },
    { from: 'p', to: 's', text: 'aprobado', kind: 'return' },
    { from: 's', to: 'r', text: 'save(reserva)' },
    { from: 's', to: 'c', text: 'reserva', kind: 'return' },
  ]"
  :activations="[{ p: 's', from: 0, to: 9 }, { p: 'a', from: 4, to: 5 }]"
/>
</div>

<!--
El controlador recibe POST /reservas con la cancha, el horario y el medio de pago, y responde 201 con un ReservaDTO.
Para simplificar no se dibujan los repositorios de Jugador y de Cancha.
-->

---

# Ejercicio 3 · Encontrá los errores

<div style="display: grid; grid-template-columns: 720px 1fr; gap: 30px; align-items: start">
  <SeqDiagram
    :w="720" :rowH="50" :labelSize="20"
    :participants="[
      { id: 'j', label: 'Jugador', actor: true },
      { id: 'c', label: ':ReservaController' },
      { id: 'a', label: ':Agenda' },
      { id: 'b', label: 'DB' },
    ]"
    :messages="[
      { from: 'j', to: 'c', text: 'POST /reservas' },
      { from: 'c', to: 'b', text: 'SELECT reservas' },
      { from: 'b', to: 'c', text: 'filas', kind: 'return' },
      { from: 'c', to: 'a', text: 'reservar()' },
      { from: 'a', to: 'a', text: 'pantalla.mostrar()' },
      { from: 'c', to: 'j', text: '201', kind: 'return' },
    ]"
    :startClick="-100"
  />
  <div style="font-size: 25px; line-height: 1.3">
    <p v-click class="rise" style="margin: 0 0 10px"><span class="nb">1</span>Ningún participante indica <strong>su capa</strong>.</p>
    <p v-click class="rise" style="margin: 0 0 10px"><span class="nb">2</span>El controlador va <strong>directo a la base</strong>: no hay servicio ni repositorio.</p>
    <p v-click class="rise" style="margin: 0 0 10px"><span class="nb">3</span><code>reservar()</code> sin parámetros: ¿qué cancha, qué horario?</p>
    <p v-click class="rise" style="margin: 0 0 10px"><span class="nb">4</span>El dominio <strong>muestra en pantalla</strong>: es trabajo de la presentación.</p>
    <p v-click class="rise" style="margin: 0"><span class="nb">5</span>Falta el <strong>cobro de la seña</strong> y no se guarda la reserva.</p>
  </div>
</div>

<!--
Dales unos minutos antes del primer clic. Pedí que cada grupo marque uno en el pizarrón.
-->

---
transition: zoom-soft
---

# Referencias

<ul class="refs">
  <li>Fowler, M. <em>Patterns of enterprise application architecture</em>. Addison-Wesley.</li>
  <li>Fowler, M. <em>Service layer</em> y <em>Anemic domain model</em>.</li>
  <li>Cockburn, A. <em>Hexagonal architecture (ports and adapters)</em>.</li>
  <li>Martin, R. C. <em>Clean architecture</em>. Prentice Hall.</li>
  <li>IBM. <em>What is monolithic architecture?</em></li>
  <li>Cloudflare. <em>What is load balancing?</em></li>
  <li>Prieto, G. <em>De un nodo a muchos · Load Balancing</em> (presentación interactiva) y <em>Nodarium</em> (simulador).</li>
</ul>

---
layout: center
transition: zoom-soft
---

# ¡Gracias!

<p class="mano" style="margin-top: 26px; transform: rotate(-2deg)">Antes de agregar servidores, preguntá dónde está el cuello.</p>

<p class="small" style="margin-top: 34px">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a> · Práctica: <a href="practica.pdf" target="_blank">practica.pdf</a></p>
