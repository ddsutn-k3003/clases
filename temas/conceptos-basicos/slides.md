---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Conceptos básicos
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 1 · T1: Recursos, abstracciones, concurrencia y redes.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 320 180"><rect pathLength="1" x="40" y="30" width="110" height="110" rx="6"/><rect pathLength="1" x="66" y="56" width="58" height="58" rx="3"/><path pathLength="1" d="M60 30 v-18 M85 30 v-18 M110 30 v-18 M135 30 v-18 M60 140 v18 M85 140 v18 M110 140 v18 M135 140 v18"/><rect pathLength="1" x="200" y="40" width="100" height="22" rx="3"/><rect pathLength="1" x="200" y="74" width="100" height="22" rx="3"/><rect pathLength="1" x="200" y="108" width="100" height="22" rx="3"/><path class="hatch" pathLength="1" d="M200 108 l22 22 M220 108 l22 22 M240 108 l22 22"/><text x="210" y="164">memoria</text></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="54" width="90" height="56" rx="4"/><rect pathLength="1" x="220" y="54" width="90" height="56" rx="4"/><path pathLength="1" d="M104 72 h110 M206 64 l10 8 -10 8 M214 96 h-110 M112 88 l-10 8 10 8"/><text x="122" y="56">pedido</text><text x="110" y="130">respuesta</text><text x="30" y="88" class="s">cliente</text><text x="232" y="88" class="s">servidor</text></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --conceptos-basicos<span class="cur"></span></div>

# Conceptos <span class="r">básicos</span>

<div class="sub rv3">Recursos, abstracciones, concurrencia y redes</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Recursos</div><div class="h-q">¿Qué necesita un software para funcionar?</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Concurrencia</div><div class="h-q">¿Qué pasa cuando dos hacen lo mismo a la vez?</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Redes</div><div class="h-q">¿Cómo se habla con otro sistema?</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Antes de dibujar la primera clase, mirá lo que el diseño no controla.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 180"><rect pathLength="1" x="40" y="30" width="110" height="110" rx="6"/><rect pathLength="1" x="66" y="56" width="58" height="58" rx="3"/><path pathLength="1" d="M60 30 v-18 M85 30 v-18 M110 30 v-18 M135 30 v-18 M60 140 v18 M85 140 v18 M110 140 v18 M135 140 v18"/><rect pathLength="1" x="200" y="40" width="100" height="22" rx="3"/><rect pathLength="1" x="200" y="74" width="100" height="22" rx="3"/><rect pathLength="1" x="200" y="108" width="100" height="22" rx="3"/><path class="hatch" pathLength="1" d="M200 108 l22 22 M220 108 l22 22 M240 108 l22 22"/><text x="210" y="164">memoria</text></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// recursos</div>

# Lo que <span class="r">condiciona</span> un diseño

<p class="q">Procesador, memoria, entrada y salida, y red: todos son finitos.</p>

---
layout: pregunta
---

<div class="kicker-mono">›// lo vieron en otras materias</div>

# ¿Qué recursos necesita un software para funcionar?

<div v-click class="resp rise">Procesador, memoria, entrada y salida, y red. <strong>Todos son finitos</strong>, y el diseño tiene que contar con eso.</div>

<!--
Apelá a Arquitectura de Computadores y Sistemas Operativos. Dejá que respondan antes de revelar.
-->

---

# Cuatro recursos que el diseño no puede ignorar

<div class="cards c4" style="margin-top: 26px">
  <div v-click class="card rise"><span class="big">CPU</span>Cálculo intensivo: encriptar, comprimir, procesar imágenes.</div>
  <div v-click class="card rise"><span class="big">Memoria</span>Lo que se puede tener cargado a la vez.</div>
  <div v-click class="card rise"><span class="big">E/S</span>Disco y periféricos: lo más lento de una operación.</div>
  <div v-click class="card rise"><span class="big">Red</span>Comunicación entre procesos y con otros sistemas.</div>
</div>

<p v-click class="small rise" style="margin-top: 34px">Muchos procesos compiten por los mismos recursos: el sistema operativo planifica, y aparecen esperas y bloqueos.</p>

---

# La memoria nunca alcanza

<div style="display: grid; grid-template-columns: 560px 1fr; gap: 50px; align-items: center; margin-top: 10px">
  <svg viewBox="0 0 560 420" class="uml">
    <rect x="10" y="10" width="540" height="400" rx="10" fill="var(--paper)" stroke="var(--ink)" stroke-width="2" />
    <text x="30" y="50" class="t-name">Datos del sistema</text>
    <text x="30" y="80" class="t-mem" style="fill:var(--muted)">millones de registros</text>
    <g v-click class="rise">
      <rect x="360" y="290" width="160" height="90" rx="8" fill="var(--paper)" stroke="var(--rojo)" stroke-width="2" />
      <text x="440" y="342" text-anchor="middle" class="t-name">Memoria</text>
    </g>
  </svg>
  <div style="line-height: 1.3">
    <p v-click class="rise">En las aplicaciones de esta materia hay <strong>muchos datos</strong>, <strong>reglas complejas</strong> y <strong>muchos pedidos a la vez</strong>.</p>
    <p v-click class="rise">Los datos viven en la base: en memoria se carga solo <strong>lo necesario</strong> para cada operación.</p>
  </div>
</div>

<!--
Fowler las llama aplicaciones empresariales. El "mundo de objetos" que se dibuja en un diagrama nunca está entero en memoria.
-->

---

# Antes de diseñar, preguntar

<ul style="line-height: 1.35; margin-top: 14px">
  <li v-click class="rise">¿La demanda es <strong>constante</strong> o tiene <strong>picos</strong> en ciertos días u horas?</li>
  <li v-click class="rise">¿La aplicación necesita más <strong>procesamiento</strong>, más <strong>memoria</strong> o ambas?</li>
  <li v-click class="rise">¿El <strong>tiempo de respuesta</strong> es crítico o puede demorarse?</li>
</ul>

<p v-click class="small rise" style="margin-top: 30px">Las respuestas cambian el diseño: lo retomamos en Atributos de calidad.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 170"><path pathLength="1" d="M20 30 h140 M20 70 h140"/><path pathLength="1" d="M160 30 q40 0 60 40 M160 70 q40 0 60 0"/><rect pathLength="1" x="220" y="50" width="80" height="44" rx="4"/><text x="234" y="80">stock</text><text x="10" y="22" class="s">Ana</text><text x="10" y="100" class="s">Bruno</text><text x="150" y="150">¿dos ventas?</text></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// concurrencia</div>

# Abstracciones y <span class="r">concurrencia</span>

<p class="q">Lo que se esconde, hasta que falla.</p>

---
layout: frase
---

# Toda abstracción no trivial, en algún grado, <span class="r">tiene fugas</span>.

<p class="bajada">Joel Spolsky, «The Law of Leaky Abstractions». Una base de datos, una red o un framework esconden detalles, hasta que fallan o se vuelven lentos.</p>

---

# Dos usuarios, un solo producto

<div style="display: grid; grid-template-columns: 760px 1fr; gap: 30px; align-items: start">
  <SeqDiagram
    :w="760" :rowH="58"
    :participants="[
      { id: 'a', label: 'Ana', actor: true },
      { id: 'p', label: ':Producto' },
      { id: 'b', label: 'Bruno', actor: true },
    ]"
    :messages="[
      { from: 'a', to: 'p', text: 'stock()' },
      { from: 'p', to: 'a', text: '1', kind: 'return' },
      { from: 'b', to: 'p', text: 'stock()' },
      { from: 'p', to: 'b', text: '1', kind: 'return' },
      { from: 'a', to: 'p', text: 'descontar(1)' },
      { from: 'b', to: 'p', text: 'descontar(1)' },
    ]"
  />
  <div style="line-height: 1.3">
    <p v-click="7" class="rise">Los dos vieron stock disponible y los dos compraron: <strong>se vendió dos veces el mismo producto</strong>.</p>
    <p v-click="8" class="rise" style="color: var(--muted)">Cada operación sola es correcta. El problema aparece cuando se intercalan.</p>
  </div>
</div>

<!--
Avanzá mensaje por mensaje y preguntá antes del último clic qué va a pasar con el stock.
Las transacciones, que resuelven esto, se ven en la clase de persistencia relacional.
-->

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="54" width="90" height="56" rx="4"/><rect pathLength="1" x="220" y="54" width="90" height="56" rx="4"/><path pathLength="1" d="M104 72 h110 M206 64 l10 8 -10 8 M214 96 h-110 M112 88 l-10 8 10 8"/><text x="122" y="56">pedido</text><text x="110" y="130">respuesta</text><text x="30" y="88" class="s">cliente</text><text x="232" y="88" class="s">servidor</text></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// redes</div>

# Quién habla con <span class="r">quién</span>

<p class="q">Pedidos, respuestas y protocolos.</p>

---

# HTTP: un pedido y una respuesta

<div class="dos" style="margin-top: 6px">
  <div v-click class="rise">
    <div class="kicker-mono">›// pedido</div>

```http
POST /pedidos HTTP/1.1
Host: tienda.example
Content-Type: application/json

{ "producto": 42, "cantidad": 1 }
```

  </div>
  <div v-click class="rise">
    <div class="kicker-mono">›// respuesta</div>

```http
HTTP/1.1 201 Created
Content-Type: application/json

{ "id": 1077 }
```

  </div>
</div>

<ul v-click class="rise" style="margin-top: 18px">
  <li><strong>Método y ruta:</strong> qué se pide y sobre qué recurso.</li>
  <li><strong>Código de estado:</strong> cómo terminó (2xx bien, 4xx error del cliente, 5xx error del servidor).</li>
</ul>

<!--
Alcanza con esto por ahora: HTTP se ve a fondo en la clase de integración sincrónica.
-->

---

# Quién habla con quién, y cómo

<UmlCanvas :w="1136" :h="360">
  <ArqBox id="nav" kind="client" x="0" y="140" :w="220" :h="84" name="Navegador" />
  <ArqBox id="app" x="420" y="140" :w="260" :h="84" name="Aplicación" />
  <ArqBox id="db" kind="db" x="880" y="10" :w="200" :h="120" name="Base" />
  <ArqBox id="ext" kind="ext" x="880" y="240" :w="256" :h="84" name="Sistema externo" />
  <Rel v-click="1" from="nav" to="app" kind="navigable" label="HTTPS" :labelDy="-4" />
  <Rel v-click="2" from="app" to="db" kind="navigable" :fromAt="0.25" :toAt="0.6" label="TCP/IP" />
  <Rel v-click="3" from="app" to="ext" kind="navigable" :fromAt="0.75" :toAt="0.5" label="HTTPS" :labelDy="30" />
</UmlCanvas>

<p v-click="3" class="small rise">Adentro de la red propia suele usarse TCP/IP directo; hacia afuera, HTTP sobre TLS.</p>

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">Los recursos son <strong>finitos</strong>: en memoria se carga solo lo necesario para cada operación.</li>
  <li v-click class="rise">Antes de diseñar, preguntar por la <strong>demanda</strong>, el <strong>procesamiento</strong> y el <strong>tiempo de respuesta</strong>.</li>
  <li v-click class="rise">Las abstracciones <strong>tienen fugas</strong>: la base, la red o el framework se notan cuando fallan.</li>
  <li v-click class="rise">Dos operaciones correctas pueden dar un resultado incorrecto si se <strong>intercalan</strong>.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>Spolsky, J. <em>The law of leaky abstractions</em>.</li>
  <li>Fowler, M. <em>Patterns of enterprise application architecture</em>. Addison-Wesley.</li>
  <li>IETF. <em>RFC 9110: HTTP semantics</em>.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">El diseño empieza por lo que no se ve en el diagrama.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
