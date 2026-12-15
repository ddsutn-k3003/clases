---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Arquitecturas de software
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 4 · T7: Monolito, escalado, load balancer y especialización.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 330 170"><ellipse pathLength="1" cx="56" cy="85" rx="46" ry="30"/><text x="38" y="93" class="t">LB</text><path pathLength="1" d="M102 78 L210 24 M104 85 L210 85 M102 92 L210 146"/><rect pathLength="1" x="212" y="6" width="96" height="36" rx="4"/><rect pathLength="1" x="212" y="67" width="96" height="36" rx="4"/><rect pathLength="1" x="212" y="128" width="96" height="36" rx="4"/><text x="236" y="31" class="s">app</text><text x="236" y="92" class="s">app</text><text x="236" y="153" class="s">app</text></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="50" width="96" height="60" rx="4"/><text x="30" y="88">server</text><path pathLength="1" d="M8 128 q50 -10 100 0"/><path pathLength="1" d="M120 80 h60"/><path pathLength="1" d="M170 72 l10 8 -10 8"/><path pathLength="1" d="M196 20 h110 v40 h-110 z M196 70 h110 v40 h-110 z M196 120 h110 v32 h-110 z"/><text x="150" y="40">¿y si son 20 req/s?</text></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --arquitecturas-de-software<span class="cur"></span></div>

# Arquitecturas de <span class="r">software</span>

<div class="sub rv3">Monolito, escalado, load balancer y especialización</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">El monolito</div><div class="h-q">Una aplicación, un nodo.</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Escalar</div><div class="h-q">Load balancer, sesiones y resiliencia, en vivo.</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Práctica</div><div class="h-q">Un pre-parcial en papel y desafíos en el simulador.</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Antes de agregar servidores, preguntá dónde está el cuello.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 160"><rect pathLength="1" x="10" y="50" width="96" height="60" rx="4"/><text x="30" y="88">server</text><path pathLength="1" d="M8 128 q50 -10 100 0"/><path pathLength="1" d="M120 80 h60"/><path pathLength="1" d="M170 72 l10 8 -10 8"/><path pathLength="1" d="M196 20 h110 v40 h-110 z M196 70 h110 v40 h-110 z M196 120 h110 v32 h-110 z"/><text x="150" y="40">¿y si son 20 req/s?</text></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// arquitecturas</div>

# La <span class="r">estructura</span> del sistema

<p class="q">Qué es una arquitectura y por qué empezar por el monolito.</p>

---
layout: frase
---

# La arquitectura es la <span class="r">estructura</span> del sistema: sus componentes, lo que muestran hacia afuera y cómo se relacionan.

---

# Los atributos eligen la arquitectura

<table style="margin-top: 6px">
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
    <p>Toda la aplicación se desarrolla y se ejecuta como <strong>una sola unidad</strong>.</p>
    <p class="kicker-mono" style="margin-top: 18px">›// ¿qué pasa si…</p>
    <ul style="line-height: 1.3">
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
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 330 170"><ellipse pathLength="1" cx="56" cy="85" rx="46" ry="30"/><text x="38" y="93" class="t">LB</text><path pathLength="1" d="M102 78 L210 24 M104 85 L210 85 M102 92 L210 146"/><rect pathLength="1" x="212" y="6" width="96" height="36" rx="4"/><rect pathLength="1" x="212" y="67" width="96" height="36" rx="4"/><rect pathLength="1" x="212" y="128" width="96" height="36" rx="4"/><text x="236" y="31" class="s">app</text><text x="236" y="92" class="s">app</text><text x="236" y="153" class="s">app</text></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// escalar</div>

# Cuando un servidor <span class="r">no alcanza</span>

<p class="q">Escalado, load balancer y resiliencia, con simulaciones en vivo.</p>

---

# Un solo nodo: el punto único de falla

<LbSim scene="spof">
  <p class="lead">Si ese servidor cae, <b>cae todo el sistema</b>.</p>
  <div class="actions">
    <button class="btn danger" data-act="kill">Tirar el servidor</button>
    <button class="btn" data-act="revive">Levantarlo</button>
  </div>
  <p v-click>Con 99,9 % de disponibilidad, son casi <b>9 horas</b> sin servicio por año.</p>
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
    <div class="slider-row" style="margin-top: 4px; color: var(--muted)">Utilización <span class="util-out ok">40%</span><span style="flex: 1"></span><button class="btn ghost" data-act="reset" style="padding: 2px 8px">Reiniciar</button></div>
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

<table style="margin-top: 8px">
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
    <p>Cada pedido va a un nodo según un criterio: el cliente, el tipo de usuario, la funcionalidad.</p>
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
    <p>Copias iguales de la misma app. Requiere un <strong>load balancer</strong>.</p>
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
  <p v-click style="color: var(--muted)">También existe <b>Source</b> (por IP de origen): el mismo cliente cae siempre en el mismo nodo.</p>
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
  <p>Dos LB comparten una <b>IP virtual</b>. Si el pasivo deja de recibir los latidos del activo, toma la IP: <b>failover</b>.</p>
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
      <ArqBox kind="cluster" x="60" y="40" :w="340" :h="170" name="App" hl />
    </UmlCanvas>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 18px; color: var(--ink)">Para simplificar los diagramas, un <strong>LB-Cluster</strong> representa N nodos con el mismo componente y un load balancer que reparte los pedidos.<TpaTag /></p>

---

# Especializar

<div style="display: grid; grid-template-columns: 640px 1fr; gap: 36px; align-items: center">
  <UmlCanvas :w="640" :h="330">
    <ArqBox id="u" kind="client" x="0" y="55" :w="170" :h="70" name="Jugadores" />
    <ArqBox id="ad" kind="client" x="0" y="225" :w="170" :h="70" name="Admin" />
    <ArqBox id="cu" kind="cluster" x="250" y="30" :w="230" :h="120" name="App jugadores" />
    <ArqBox id="ca" kind="cluster" x="250" y="200" :w="230" :h="120" name="App admin" />
    <ArqBox id="dbx" kind="db" x="540" y="110" :w="100" :h="120" name="DB" />
    <Rel from="u" to="cu" kind="navigable" />
    <Rel from="ad" to="ca" kind="navigable" />
    <Rel from="cu" to="dbx" kind="navigable" />
    <Rel from="ca" to="dbx" kind="navigable" />
  </UmlCanvas>
  <div style="line-height: 1.3">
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
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 160"><rect pathLength="1" x="10" y="10" width="160" height="140" rx="6"/><path pathLength="1" d="M30 44 h110 M30 74 h90 M30 104 h100"/><path pathLength="1" d="M200 140 l70 -100 l20 14 l-70 100 l-24 8 Z"/><text x="190" y="30">en papel</text></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// práctica</div>

# Manos a la <span class="r">obra</span>

<p class="q">Como en el pre-parcial: arquitectura, secuencia y errores. Después, a probarlo.</p>

---

# ReservaCancha

<p class="lead" style="margin-top: 6px">Una aplicación web para reservar canchas de pádel en un club.</p>

<ul style="line-height: 1.35; margin-top: 16px">
  <li v-click class="rise">Los <strong>jugadores</strong> consultan canchas y horarios, y reservan pagando una seña con <strong>EmepePagos</strong>, un sistema externo.</li>
  <li v-click class="rise">La <strong>administración</strong> del club saca reportes de ocupación y facturación.</li>
  <li v-click class="rise">Hoy todo corre en <strong>una sola aplicación</strong> con una base de datos.</li>
</ul>

<p v-click class="small rise" style="margin-top: 24px">El enunciado completo y la resolución están en el PDF de la práctica.</p>

---

# Ejercicio 1 · Arquitectura

<p style="line-height: 1.3; margin-top: 4px">Los domingos a las 18 h se habilitan las reservas de la semana. A esa hora la aplicación se vuelve lenta y algunos jugadores reciben errores. En paralelo, la administración genera sus reportes.</p>

<div style="line-height: 1.3; margin-top: 18px">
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

<p style="line-height: 1.3; margin-top: 4px"><strong>Reservar cancha.</strong> El jugador elige cancha y horario. Se verifica que la cancha esté libre en ese horario, se cobra la seña con EmepePagos y se registra la reserva.</p>

<ul style="line-height: 1.3; margin-top: 18px">
  <li v-click class="rise">Diagrama de secuencia <strong>de alto nivel</strong>: no hace falta modelar todos los mensajes del dominio.</li>
  <li v-click class="rise">Tienen que aparecer los elementos de la arquitectura en capas, indicando <strong>a qué capa pertenece</strong> cada uno.</li>
  <li v-click class="rise">Ningún parámetro vacío y ningún dato que salga de la nada.</li>
</ul>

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
  <div style="line-height: 1.3">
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

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">Los <strong>atributos de calidad</strong> eligen la arquitectura.</li>
  <li v-click class="rise">Un solo nodo es un <strong>punto único de falla</strong> y tiene techo.</li>
  <li v-click class="rise">Escalar horizontalmente pide un <strong>load balancer</strong> y nodos <strong>sin estado</strong>.</li>
  <li v-click class="rise">Escalar <strong>mueve el cuello de botella</strong>: después del servidor, la base.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>IBM. <em>What is monolithic architecture?</em></li>
  <li>Cloudflare. <em>What is load balancing?</em></li>
  <li>Prieto, G. <em>De un nodo a muchos · Load Balancing</em> (presentación interactiva) y <em>Nodarium</em> (simulador).</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">Antes de agregar servidores, preguntá dónde está el cuello.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a> · Práctica: <a href="practica.pdf" target="_blank">practica.pdf</a></p>
