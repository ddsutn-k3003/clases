---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Patrones de diseño 1
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 2 · T3: Strategy, State y Facade: los que el TPA usa desde la primera entrega.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 320 180"><rect pathLength="1" x="100" y="10" width="140" height="44" rx="4"/><text x="114" y="40" class="s">«interface»</text><rect pathLength="1" x="10" y="120" width="96" height="40" rx="4"/><rect pathLength="1" x="124" y="120" width="96" height="40" rx="4"/><rect pathLength="1" x="238" y="120" width="76" height="40" rx="4"/><path pathLength="1" d="M58 120 v-30 h214 v30 M172 120 v-30 M172 90 v-22 M162 68 l10 -14 10 14 Z"/></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 320 170"><rect pathLength="1" x="10" y="60" width="90" height="44" rx="20"/><rect pathLength="1" x="150" y="10" width="150" height="44" rx="20"/><rect pathLength="1" x="150" y="112" width="150" height="44" rx="20"/><path pathLength="1" d="M100 74 q30 -40 48 -44 M100 92 q30 40 48 42"/><text x="24" y="90" class="s">nuevo</text><text x="166" y="40" class="s">confirmado</text><text x="170" y="142" class="s">cancelado</text></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --patrones-de-diseno-1<span class="cur"></span></div>

# Patrones de <span class="r">diseño</span> 1

<div class="sub rv3">Strategy, State y Facade: los que el TPA usa desde la primera entrega</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Repaso</div><div class="h-q">Herencia, interfaces y polimorfismo.</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Tres patrones</div><div class="h-q">Un problema, una solución con nombre.</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">El TPA</div><div class="h-q">Primera revisión del trabajo práctico.</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Primero el problema, después el patrón.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 170"><rect pathLength="1" x="90" y="10" width="120" height="44" rx="4"/><path pathLength="1" d="M150 54 v30 M140 66 l10 -14 10 14 Z"/><path pathLength="1" d="M60 110 v-26 h180 v26"/><rect pathLength="1" x="10" y="110" width="110" height="44" rx="4"/><rect pathLength="1" x="180" y="110" width="110" height="44" rx="4"/><text x="104" y="40" class="s">MedioDePago</text></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// repaso</div>

# Lo que hay que tener <span class="r">fresco</span>

<p class="q">Sin esto, ningún patrón tiene sentido.</p>

---
layout: pregunta
---

<div class="kicker-mono">›// pensalo</div>

# Una Tarjeta y el Efectivo saben pagar. ¿Qué tienen en común?

<div v-click class="resp rise">Los dos <strong>entienden el mismo mensaje</strong>: <code>pagar(monto)</code>. Si eso se expresa con una interfaz, quien paga no necesita saber cuál de los dos tiene.</div>

---

# Clase abstracta o interfaz

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px">
  <div v-click class="rise">
    <UmlCanvas :w="520" :h="290">
      <ClassBox x="110" y="0" :w="300" name="MedioDePago" stereotype="interface" :methods="['+ pagar(monto): Boolean']" />
      <ClassBox x="0" y="226" :w="220" compact name="Tarjeta" />
      <ClassBox x="300" y="226" :w="220" compact name="Efectivo" />
      <Rel from="Tarjeta" to="MedioDePago" fromSide="top" toSide="bottom" :toAt="0.25" kind="realization" />
      <Rel from="Efectivo" to="MedioDePago" fromSide="top" toSide="bottom" :toAt="0.75" kind="realization" />
    </UmlCanvas>
    <p style="margin-top: 14px"><strong>Interfaz:</strong> solo el contrato. Una clase puede implementar varias.</p>
  </div>
  <div v-click class="rise">
    <UmlCanvas :w="520" :h="290">
      <ClassBox x="110" y="0" :w="300" name="Empleado" abstract :attrs="['- sueldoBase: Decimal']" :methods="['+ sueldo(): Decimal']" />
      <ClassBox x="0" y="226" :w="220" compact name="Vendedor" />
      <ClassBox x="300" y="226" :w="220" compact name="Gerente" />
      <Rel from="Vendedor" to="Empleado" fromSide="top" toSide="bottom" :toAt="0.25" kind="generalization" />
      <Rel from="Gerente" to="Empleado" fromSide="top" toSide="bottom" :toAt="0.75" kind="generalization" />
    </UmlCanvas>
    <p style="margin-top: 14px"><strong>Clase abstracta:</strong> contrato, estado y comportamiento común. Se hereda de una sola.</p>
  </div>
</div>

---

# Polimorfismo

<div class="code-m" style="margin-top: 10px">

```java
List<MedioDePago> medios = List.of(new Tarjeta(), new Efectivo());

for (MedioDePago medio : medios) {
    medio.pagar(monto);   // cada uno sabe cómo hacerlo
}
```

</div>

<p v-click class="lead rise" style="margin-top: 30px">El que llama no pregunta de qué clase es el objeto: <strong>le manda el mensaje</strong>.</p>

<p v-click class="small rise" style="margin-top: 10px">Todos los patrones de hoy se apoyan en esto.</p>

---

# Heredar o componer

<div class="dos" style="margin-top: 18px">
  <div v-click class="rise">
    <h2>Herencia</h2>
    <p>«Es un». Se decide al compilar y no cambia: un Vendedor <strong>es</strong> un Empleado para siempre.</p>
  </div>
  <div v-click class="rise">
    <h2>Composición</h2>
    <p>«Tiene un». Se puede cambiar mientras el programa corre: un Pedido <strong>tiene</strong> un medio de pago y puede cambiarlo.</p>
  </div>
</div>

<p v-click class="lead rise" style="margin-top: 40px">Cuando lo que varía es un <span style="color: var(--rojo)">comportamiento</span>, conviene componer.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 180"><rect pathLength="1" x="100" y="10" width="140" height="44" rx="4"/><text x="114" y="40" class="s">«interface»</text><rect pathLength="1" x="10" y="120" width="96" height="40" rx="4"/><rect pathLength="1" x="124" y="120" width="96" height="40" rx="4"/><rect pathLength="1" x="238" y="120" width="76" height="40" rx="4"/><path pathLength="1" d="M58 120 v-30 h214 v30 M172 120 v-30 M172 90 v-22 M162 68 l10 -14 10 14 Z"/></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// patrones</div>

# Soluciones con <span class="r">nombre</span>

<p class="q">Problemas que aparecen en cualquier dominio, resueltos de la misma forma.</p>

---

# Qué es un patrón de diseño

<p class="lead" style="margin-top: 10px">Una solución ya probada a un problema que se repite, más allá de un dominio en particular.</p>

<div class="cards c4" style="margin-top: 34px">
  <div v-click class="card rise"><span class="big">Nombre</span>Para hablar del diseño en una palabra.</div>
  <div v-click class="card rise"><span class="big">Problema</span>Cuándo aparece.</div>
  <div v-click class="card rise"><span class="big">Solución</span>Estructura y roles.</div>
  <div v-click class="card gris rise"><span class="big">Costo</span>Qué se gana y qué se paga.</div>
</div>

<p v-click class="small rise" style="margin-top: 30px; color: var(--ink)">Saber cuándo <strong>no</strong> aplicar un patrón es casi tan importante como saber aplicarlo: casi siempre suma complejidad.</p>

<!--
Los cuatro de hoy están en el libro de Gamma y otros (1994). El resto de los patrones se ven en el segundo cuatrimestre.
-->

---
layout: section
---

<div class="kicker">Patrón de comportamiento</div>

# Strategy

---

# Un pedido calcula su envío

<div class="code-s">

```java
public Decimal costoEnvio() {
    if (tipoEnvio.equals("MOTO"))    return distanciaKm() * 450;
    if (tipoEnvio.equals("CORREO"))  return 3000 + pesoKg() * 800;
    if (tipoEnvio.equals("RETIRO"))  return 0;
    throw new IllegalStateException("Tipo de envío desconocido");
}
```

</div>

<div v-click class="resp rise" style="margin-top: 26px"><strong>Requerimiento nuevo:</strong> envíos por drone. ¿Qué hay que tocar?</div>

<div v-click class="resp rise">El método entero, y cada vez que aparezca otro tipo. Pedido cambia por razones que no son suyas.</div>

<!--
Antes del segundo clic, dejá que lo digan ellos. Si alguien dice "otro if", preguntá cuántas veces vamos a hacer eso en el año.
-->

---

# La solución: cada forma de envío, un objeto

<UmlCanvas :w="1136" :h="420">
  <ClassBox v-click="1" x="0" y="20" :w="330" name="Pedido" :attrs="['- envio: Envio']" :methods="['+ costoEnvio(): Decimal', '+ setEnvio(e: Envio)']" />
  <ClassBox v-click="2" x="480" y="20" :w="360" name="Envio" stereotype="interface" :methods="['+ costo(p: Pedido): Decimal']" />
  <Rel v-click="2" from="Pedido" to="Envio" kind="navigable" :fromAt="0.32" :toAt="0.55" tm="1" />
  <ClassBox v-click="3" x="300" y="300" :w="230" compact name="EnvioMoto" />
  <ClassBox v-click="3" x="560" y="300" :w="240" compact name="EnvioCorreo" />
  <ClassBox v-click="3" x="830" y="300" :w="250" compact name="EnvioDrone" tone="azul" />
  <Rel v-click="3" from="EnvioMoto" to="Envio" fromSide="top" toSide="bottom" :toAt="0.2" kind="realization" />
  <Rel v-click="3" from="EnvioCorreo" to="Envio" fromSide="top" toSide="bottom" :toAt="0.5" kind="realization" />
  <Rel v-click="3" from="EnvioDrone" to="Envio" fromSide="top" toSide="bottom" :toAt="0.8" kind="realization" />
</UmlCanvas>

<p v-click="4" class="small rise" style="color: var(--ink)">Pedido delega en <code>envio.costo(this)</code>. El drone es una clase nueva: <strong>Pedido no se toca</strong>.</p>

---

# Roles de Strategy

<table class="roles" style="margin-top: 10px">
  <tr v-click class="rise"><td>Contexto</td><td>Pedido. Conoce una estrategia y le delega el cálculo, sin saber cuál es.</td></tr>
  <tr v-click class="rise"><td>Estrategia</td><td>Envio. La interfaz común a todas las variantes.</td></tr>
  <tr v-click class="rise"><td>Estrategia concreta</td><td>EnvioMoto, EnvioCorreo… Cada variante del algoritmo.</td></tr>
  <tr v-click class="rise"><td>Cliente</td><td>Quien elige la estrategia y se la configura al contexto.</td></tr>
</table>

<p v-click class="small rise" style="margin-top: 26px; color: var(--ink)">Elegir la estrategia y ejecutarla son <strong>dos momentos distintos</strong>, y suelen ocurrir en lugares distintos.</p>

---

# Qué se gana y qué se paga

<div class="dos" style="margin-top: 14px">
  <div v-click class="rise">
    <h2>Se gana</h2>
    <ul>
      <li>Variantes nuevas <strong>sin tocar</strong> el contexto.</li>
      <li>Cada algoritmo encapsulado y testeable solo.</li>
      <li>Se cambia mientras el programa corre.</li>
    </ul>
  </div>
  <div v-click class="rise">
    <h2>Se paga</h2>
    <ul>
      <li>Más clases.</li>
      <li>El cliente tiene que conocer las estrategias para elegir.</li>
      <li>Una interfaz demasiado genérica para todas.</li>
    </ul>
  </div>
</div>

---
layout: section
---

<div class="kicker">Patrón de comportamiento</div>

# State

---

# El pedido tiene un ciclo de vida

<TpaTag nota="El TPA tiene una máquina de estados" />

<svg viewBox="0 0 1136 400" class="uml" style="margin-top: 10px">
  <defs>
    <marker id="st-a" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="20" markerHeight="20" orient="auto" markerUnits="userSpaceOnUse"><path d="M2 2 L18 10 L2 18 Z" fill="var(--ink)" /></marker>
  </defs>
  <circle cx="18" cy="150" r="14" fill="var(--ink)" />
  <path d="M32 150 H58" class="tr" marker-end="url(#st-a)" />
  <rect x="60" y="115" width="190" height="70" rx="30" class="st" /><text x="155" y="158" text-anchor="middle" class="t-name">Pendiente</text>
  <g v-click="1">
    <path d="M250 150 H368" class="tr" marker-end="url(#st-a)" />
    <text x="309" y="106" text-anchor="middle" class="t-lbl halo">confirmar()</text><text x="309" y="106" text-anchor="middle" class="t-lbl">confirmar()</text>
    <rect x="370" y="115" width="210" height="70" rx="30" class="st" /><text x="475" y="158" text-anchor="middle" class="t-name">Confirmado</text>
  </g>
  <g v-click="2">
    <path d="M580 150 H698" class="tr" marker-end="url(#st-a)" />
    <text x="639" y="106" text-anchor="middle" class="t-lbl halo">despachar()</text><text x="639" y="106" text-anchor="middle" class="t-lbl">despachar()</text>
    <rect x="700" y="115" width="210" height="70" rx="30" class="st" /><text x="805" y="158" text-anchor="middle" class="t-name">Despachado</text>
    <path d="M910 150 H948" class="tr" marker-end="url(#st-a)" />
    <rect x="950" y="115" width="186" height="70" rx="30" class="st" /><text x="1043" y="158" text-anchor="middle" class="t-name">Entregado</text>
  </g>
  <g v-click="3">
    <rect x="370" y="300" width="210" height="70" rx="30" class="st hl" /><text x="475" y="343" text-anchor="middle" class="t-name">Cancelado</text>
    <path d="M155 185 V335 H368" class="tr" marker-end="url(#st-a)" />
    <path d="M475 185 V298" class="tr" marker-end="url(#st-a)" />
    <text x="166" y="270" class="t-lbl halo">cancelar()</text><text x="166" y="270" class="t-lbl">cancelar()</text>
    <text x="487" y="250" class="t-lbl halo">cancelar()</text><text x="487" y="250" class="t-lbl">cancelar()</text>
  </g>
</svg>

<p v-click="4" class="small rise" style="color: var(--ink)">Un Despachado <strong>no</strong> se puede cancelar, y un Cancelado no se puede despachar: lo que se puede hacer depende del estado.</p>

---

# Sin patrón: un switch en cada método

<div class="code-s">

```java
public void cancelar() {
    switch (estado) {
        case "PENDIENTE", "CONFIRMADO" -> estado = "CANCELADO";
        case "DESPACHADO" -> throw new NoSePuede("ya salió");
        case "CANCELADO"  -> throw new NoSePuede("ya estaba cancelado");
    }
}
public void despachar() { switch (estado) { /* otra vez lo mismo */ } }
```

</div>

<div v-click class="resp rise" style="margin-top: 20px">Cada estado nuevo obliga a recorrer <strong>todos</strong> los métodos. Las reglas de un estado quedan repartidas en todo el código.</div>

---

# La solución: cada estado, un objeto

<UmlCanvas :w="1136" :h="430">
  <ClassBox v-click="1" x="0" y="20" :w="370" name="Pedido" :attrs="['- estado: EstadoPedido']" :methods="['+ cancelar()', '+ setEstado(e: EstadoPedido)']" />
  <ClassBox v-click="2" x="520" y="10" :w="380" name="EstadoPedido" stereotype="interface" :methods="['+ confirmar(p: Pedido)', '+ despachar(p: Pedido)', '+ cancelar(p: Pedido)']" />
  <Rel v-click="2" from="Pedido" to="EstadoPedido" kind="navigable" :fromAt="0.32" :toAt="0.4" tm="1" />
  <ClassBox v-click="3" x="190" y="330" :w="220" compact name="Pendiente" />
  <ClassBox v-click="3" x="440" y="330" :w="230" compact name="Confirmado" />
  <ClassBox v-click="3" x="700" y="330" :w="230" compact name="Despachado" />
  <ClassBox v-click="3" x="960" y="330" :w="176" compact name="Cancelado" />
  <Rel v-click="3" from="Pendiente" to="EstadoPedido" fromSide="top" toSide="bottom" :toAt="0.1" kind="realization" />
  <Rel v-click="3" from="Confirmado" to="EstadoPedido" fromSide="top" toSide="bottom" :toAt="0.4" kind="realization" />
  <Rel v-click="3" from="Despachado" to="EstadoPedido" fromSide="top" toSide="bottom" :toAt="0.7" kind="realization" />
  <Rel v-click="3" from="Cancelado" to="EstadoPedido" fromSide="top" toSide="bottom" :toAt="0.95" kind="realization" />
</UmlCanvas>

---

# Cada estado decide la transición

<div class="code-s">

```java
public class Confirmado implements EstadoPedido {
    public void despachar(Pedido p) { p.setEstado(new Despachado()); }
    public void cancelar(Pedido p)  { p.setEstado(new Cancelado()); }
    public void confirmar(Pedido p) { throw new NoSePuede("ya está confirmado"); }
}

// en Pedido
public void cancelar() { estado.cancelar(this); }
```

</div>

<p v-click class="small rise" style="margin-top: 18px; color: var(--ink)">El Pedido ya no pregunta en qué estado está: <strong>le delega al estado</strong>. Las reglas de cada estado viven juntas.</p>

---
layout: pregunta
---

<div class="kicker-mono">›// strategy o state</div>

# Los dos diagramas son casi iguales. ¿Cuál es la diferencia?

<div v-click class="resp rise">En <strong>State</strong> el objeto cambia de estado <strong>solo</strong>, como consecuencia de su comportamiento (confirmar lo pasa a Confirmado).</div>

<div v-click class="resp rise">En <strong>Strategy</strong> la variante la elige <strong>alguien de afuera</strong>. Si el estado se cambia a mano con un setter, es una estrategia.</div>

<!--
Es la pregunta de parcial clásica de este tema. Dales tiempo antes del primer clic.
-->

---

# Qué se gana y qué se paga

<div class="dos" style="margin-top: 14px">
  <div v-click class="rise">
    <h2>Se gana</h2>
    <ul>
      <li>Las reglas de cada estado, en un solo lugar.</li>
      <li>Estados nuevos sin tocar los existentes.</li>
      <li>Las transiciones quedan explícitas.</li>
    </ul>
  </div>
  <div v-click class="rise">
    <h2>Se paga</h2>
    <ul>
      <li>Una clase por estado.</li>
      <li>Sobrediseño si los estados casi no cambian el comportamiento.</li>
    </ul>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 30px; color: var(--ink)">No todo lo que tiene una secuencia de estados pide el patrón: tiene que haber <strong>comportamiento que dependa del estado</strong>.</p>

---
layout: section
---

<div class="kicker">Patrón estructural</div>

# Facade

---

# Confirmar un pedido toca cuatro subsistemas

<UmlCanvas :w="1136" :h="380">
  <ClassBox x="0" y="150" :w="260" compact name="PedidoController" />
  <ClassBox v-click="1" x="560" y="0" :w="220" compact name="Stock" tone="gris" />
  <ClassBox v-click="1" x="860" y="100" :w="230" compact name="Pagos" tone="gris" />
  <ClassBox v-click="1" x="860" y="230" :w="230" compact name="Facturación" tone="gris" />
  <ClassBox v-click="1" x="560" y="320" :w="220" compact name="Envíos" tone="gris" />
  <Rel v-click="1" from="PedidoController" to="Stock" kind="dependency" :fromAt="0.2" />
  <Rel v-click="1" from="PedidoController" to="Pagos" kind="dependency" :fromAt="0.4" />
  <Rel v-click="1" from="PedidoController" to="Facturación" kind="dependency" :fromAt="0.6" />
  <Rel v-click="1" from="PedidoController" to="Envíos" kind="dependency" :fromAt="0.8" />
</UmlCanvas>

<p v-click="2" class="small rise" style="color: var(--ink)">Cada cliente que quiera confirmar un pedido tiene que conocer los cuatro, y el orden correcto en que se llaman.</p>

---

# La solución: un punto de entrada

<UmlCanvas :w="1136" :h="380">
  <ClassBox x="0" y="150" :w="260" compact name="PedidoController" />
  <ClassBox x="340" y="130" :w="300" name="GestorDePedidos" :methods="['+ confirmar(pedidoId)']" hl tone="azul" />
  <ClassBox x="760" y="0" :w="220" compact name="Stock" tone="gris" />
  <ClassBox x="900" y="110" :w="230" compact name="Pagos" tone="gris" />
  <ClassBox x="900" y="230" :w="230" compact name="Facturación" tone="gris" />
  <ClassBox x="760" y="320" :w="220" compact name="Envíos" tone="gris" />
  <Rel from="PedidoController" to="GestorDePedidos" kind="navigable" :toAt="0.4" />
  <Rel v-click="1" from="GestorDePedidos" to="Stock" kind="dependency" :fromAt="0.2" />
  <Rel v-click="1" from="GestorDePedidos" to="Pagos" kind="dependency" :fromAt="0.4" />
  <Rel v-click="1" from="GestorDePedidos" to="Facturación" kind="dependency" :fromAt="0.6" />
  <Rel v-click="1" from="GestorDePedidos" to="Envíos" kind="dependency" :fromAt="0.8" />
</UmlCanvas>

<p v-click="2" class="small rise" style="color: var(--ink)">La <strong>fachada</strong> sabe a quién delegar cada pedido. Los subsistemas no la conocen.</p>

---

# Facade: roles y costo

<table class="roles" style="margin-top: 6px">
  <tr v-click class="rise"><td>Cliente</td><td>Quiere usar una funcionalidad del subsistema.</td></tr>
  <tr v-click class="rise"><td>Fachada</td><td>Ofrece una interfaz simple y delega en las clases que corresponden.</td></tr>
  <tr v-click class="rise"><td>Subsistema</td><td>Hace el trabajo. No sabe que existe la fachada.</td></tr>
</table>

<div v-click class="resp rise" style="margin-top: 30px"><strong>Se gana</strong> bajo acoplamiento entre clientes y subsistema. <strong>Se paga</strong> si la fachada acumula operaciones sin relación: termina siendo un objeto que hace de todo.</div>

<!--
Adelantá que la capa de servicios, que se ve en Diseño por capas 2, es una fachada sobre el dominio.
-->

---
layout: pregunta
---

<div class="kicker-mono">›// ¿cuál es?</div>

# Un problema, un patrón

<table style="margin-top: 6px">
  <tr><th>Situación</th><th>Patrón</th></tr>
  <tr><td>El precio de una suscripción depende del plan que eligió el usuario.</td><td v-click>Strategy</td></tr>
  <tr><td>Un turno pasa de reservado a confirmado o cancelado, y cada acción depende de dónde está.</td><td v-click>State</td></tr>
  <tr><td>Cerrar una venta exige coordinar cinco subsistemas.</td><td v-click>Facade</td></tr>
</table>

<!--
Leé cada situación y pedí que respondan antes de revelar. Si dudan entre Strategy y State en la segunda, volvé a la diapositiva de la diferencia.
-->

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 160"><path pathLength="1" d="M30 10 h80 v120 l-40 -26 l-40 26 Z"/><text x="46" y="64" class="t">TPA</text><rect pathLength="1" x="150" y="30" width="140" height="110" rx="6"/><path pathLength="1" d="M168 62 h100 M168 90 h80 M168 118 h90"/></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// tpa</div>

# Primera revisión del <span class="r">TPA</span>

<p class="q">Qué pide la primera entrega y dónde aparecen estos patrones.</p>

---

# La primera entrega: el dominio

<TpaTag nota="Entrega 1" />

<ul style="line-height: 1.35; margin-top: 14px">
  <li v-click class="rise">Cada uno arma <strong>el dominio de su parte</strong> del sistema: clases, relaciones y reglas de negocio.</li>
  <li v-click class="rise">Todavía no se expone ningún servicio: el foco es el <strong>modelo</strong>.</li>
  <li v-click class="rise">Se entrega el código, los diagramas de clases y de secuencia, y los tests.</li>
</ul>

<!--
Completar con el contexto del TPA del año cuando esté definido. Mostrá el enunciado y el repositorio base.
-->

---

# Dónde aparecen los patrones de hoy

<TpaTag />

<div class="cards c3" style="margin-top: 20px">
  <div v-click class="card rise"><span class="big">Strategy</span>En las reglas de negocio que cambian según un tipo o una configuración.</div>
  <div v-click class="card rise"><span class="big">State</span>En el ciclo de vida de la entidad principal: la máquina de estados del TPA.</div>
  <div v-click class="card rise"><span class="big">Facade</span>Como punto de entrada a cada parte del sistema.</div>
</div>

---

# Para la próxima clase

<ul style="line-height: 1.35; margin-top: 14px">
  <li v-click class="rise">Ver el video de <strong>introducción al TPA</strong> y el de <strong>configuración del entorno</strong>.</li>
  <li v-click class="rise">Crear el repositorio a partir del <strong>repositorio base</strong>.</li>
  <li v-click class="rise">Leer el enunciado y traer dudas: <strong>se resuelven en clase o en Discord</strong>.</li>
</ul>

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">Un patrón es una <strong>solución con nombre</strong> a un problema que se repite.</li>
  <li v-click class="rise"><strong>Strategy</strong>: cada variante de un algoritmo, un objeto intercambiable.</li>
  <li v-click class="rise"><strong>State</strong>: cada estado decide qué se puede hacer y a qué estado se pasa.</li>
  <li v-click class="rise"><strong>Facade</strong>: un punto de entrada simple a varios subsistemas.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>Gamma, E., Helm, R., Johnson, R. y Vlissides, J. <em>Design patterns: elements of reusable object-oriented software</em>. Addison-Wesley.</li>
  <li>Shvets, A. <em>Dive into design patterns</em>.</li>
  <li>Refactoring Guru. <em>Design patterns</em>.</li>
  <li>SourceMaking. <em>Design patterns</em>.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">El objetivo es que el próximo cambio cueste poco.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
