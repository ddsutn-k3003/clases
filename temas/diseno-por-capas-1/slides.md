---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Diseño por capas 1
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 3 · T4: Cliente-servidor, tres niveles y las piezas de cada capa.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 330 200"><text x="6" y="28" class="t">capas</text><path pathLength="1" d="M6 36 q20 6 40 0 t40 0"/><rect pathLength="1" x="20" y="56" width="280" height="38" rx="4"/><rect pathLength="1" x="24" y="102" width="276" height="38" rx="4"/><rect pathLength="1" x="18" y="148" width="284" height="38" rx="4"/><path class="hatch" pathLength="1" d="M40 148 l38 38 M70 148 l38 38 M100 148 l38 38 M130 148 l38 38"/><text x="190" y="82">presentación</text><text x="216" y="128">dominio</text><text x="226" y="174">datos</text></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 320 160"><rect pathLength="1" x="6" y="50" width="80" height="60" rx="4"/><rect pathLength="1" x="120" y="50" width="80" height="60" rx="4"/><ellipse pathLength="1" cx="274" cy="58" rx="38" ry="10"/><path pathLength="1" d="M236 58 v52 q38 18 76 0 v-52"/><path pathLength="1" d="M86 80 h34 M200 80 h36"/><text x="14" y="140" class="s">cliente</text><text x="124" y="140" class="s">lógica</text><text x="250" y="150" class="s">datos</text></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --diseno-por-capas-1<span class="cur"></span></div>

# Diseño por <span class="r">capas</span> 1

<div class="sub rv3">Cliente-servidor, tres niveles y las piezas de cada capa</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Niveles</div><div class="h-q">Cliente, servidor y los tres niveles.</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Capas</div><div class="h-q">Cada parte de la aplicación, con un solo trabajo.</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Dominio y datos</div><div class="h-q">Dónde vive la regla y cómo se persiste.</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Una capa, un trabajo.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 320 160"><rect pathLength="1" x="6" y="50" width="80" height="60" rx="4"/><rect pathLength="1" x="120" y="50" width="80" height="60" rx="4"/><ellipse pathLength="1" cx="274" cy="58" rx="38" ry="10"/><path pathLength="1" d="M236 58 v52 q38 18 76 0 v-52"/><path pathLength="1" d="M86 80 h34 M200 80 h36"/><text x="14" y="140" class="s">cliente</text><text x="124" y="140" class="s">lógica</text><text x="250" y="150" class="s">datos</text></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// niveles</div>

# Una aplicación por <span class="r">dentro</span>

<p class="q">¿Qué tienen en común casi todas las aplicaciones?</p>

---
layout: pregunta
---

<div class="kicker-mono">›// pensalo con el de al lado</div>

# ¿Qué partes tiene casi cualquier aplicación?

<div class="cards c4 tight" style="margin-top: 26px; max-width: 1100px">
  <div v-click class="card rise"><span class="big">Interfaz</span>Pantallas o APIs para quien la usa.</div>
  <div v-click class="card rise"><span class="big">Reglas</span>Un negocio complejo y que cambia.</div>
  <div v-click class="card rise"><span class="big">Datos</span>Millones de registros que duran años.</div>
  <div v-click class="card rise"><span class="big">Integraciones</span>Sistemas externos que ya resuelven algo.</div>
</div>

<p v-click class="small rise" style="margin-top: 26px; color: var(--ink)">Y todo eso, atendiendo <strong>muchos pedidos al mismo tiempo</strong>.</p>

---

# Cliente y servidor

<div style="display: grid; grid-template-columns: 640px 1fr; gap: 40px; align-items: center">
  <UmlCanvas :w="640" :h="220">
    <ArqBox id="c" kind="client" x="0" y="60" :w="210" :h="90" name="Cliente" />
    <ArqBox id="s" x="420" y="60" :w="220" :h="90" name="Servidor" />
    <Rel v-click="1" from="c" to="s" kind="navigable" :fromAt="0.3" :toAt="0.3" label="pedido" :labelDy="-6" />
    <Rel v-click="2" from="s" to="c" kind="dependency" fromSide="left" toSide="right" :fromAt="0.75" :toAt="0.75" label="respuesta" :labelDy="52" />
  </UmlCanvas>
  <div style="line-height: 1.3">
    <p v-click="1" class="rise">El <strong>cliente</strong> accede a recursos o servicios de otro proceso.</p>
    <p v-click="2" class="rise">El <strong>servidor</strong> los provee a través de la red.</p>
    <p v-click="3" class="rise" style="color: var(--muted)">No es solo navegador y servidor: el dominio, por ejemplo, es cliente de los datos.</p>
  </div>
</div>

---

# Arquitectura de tres niveles

<UmlCanvas :w="1136" :h="330">
  <ArqBox v-click="1" kind="node" x="0" y="80" :w="300" :h="200" name="Presentación" />
  <ArqBox v-click="1" kind="client" x="30" y="170" :w="240" :h="76" name="Navegador" />
  <ArqBox v-click="2" kind="node" x="410" y="80" :w="300" :h="200" name="Lógica" />
  <ArqBox v-click="2" id="app" x="440" y="170" :w="240" :h="76" name="Aplicación" />
  <ArqBox v-click="3" kind="node" x="820" y="80" :w="300" :h="200" name="Datos" />
  <ArqBox v-click="3" id="db" kind="db" x="890" y="150" :w="160" :h="110" name="Base" />
  <Rel v-click="2" from="Navegador" to="app" kind="navigable" />
  <Rel v-click="3" from="app" to="db" kind="navigable" />
</UmlCanvas>

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 40px; line-height: 1.3; margin-top: 8px">
  <p v-click="1" class="rise">Interacción con el usuario: interfaces y APIs.</p>
  <p v-click="2" class="rise">Las reglas de negocio.</p>
  <p v-click="3" class="rise">Las estructuras y bases de datos.</p>
</div>

---
layout: pregunta
---

<div class="kicker-mono">›// ¿en qué nivel?</div>

# Una tienda en línea. ¿Dónde va cada cosa?

<table style="margin-top: 6px">
  <tr><th>Operación</th><th>Nivel</th></tr>
  <tr><td>Mostrar el carrito con el total</td><td v-click>Presentación</td></tr>
  <tr><td>Aplicar un descuento por compra mayorista</td><td v-click>Lógica</td></tr>
  <tr><td>Guardar el pedido confirmado</td><td v-click>Datos</td></tr>
  <tr><td>Revisar si hay stock antes de cobrar</td><td v-click>Lógica</td></tr>
</table>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 150"><rect pathLength="1" x="10" y="10" width="120" height="44" rx="4"/><text x="26" y="40">Controller</text><path pathLength="1" d="M70 56 v34"/><path pathLength="1" d="M62 82 l8 10 8-10"/><rect pathLength="1" x="10" y="96" width="120" height="44" rx="4"/><text x="30" y="126">Dominio</text><path pathLength="1" d="M132 118 q60 0 80 -50"/><text x="170" y="40">¿quién hace qué?</text></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// capas</div>

# Responsabilidades <span class="r">separadas</span>

<p class="q">Dentro de la aplicación, cada parte tiene un solo trabajo.</p>

---

# Capas, según Fowler

<div style="display: grid; grid-template-columns: 560px 1fr; gap: 40px; align-items: center">
  <UmlCanvas :w="560" :h="420">
    <ArqBox kind="layer" x="0" y="0" :w="420" :h="110" name="Presentación" tone="rosa" />
    <ArqBox kind="layer" x="0" y="150" :w="420" :h="110" name="Dominio" tone="rosa" hl />
    <ArqBox kind="layer" x="0" y="300" :w="420" :h="110" name="Datos" tone="rosa" />
    <rect x="450" y="0" width="100" height="410" rx="10" fill="var(--paper)" stroke="var(--ink)" stroke-width="2.5" stroke-dasharray="10 7" />
    <text x="500" y="205" text-anchor="middle" class="t-name" transform="rotate(-90 500 205)">Transversales</text>
    <path d="M210 112 V146 M210 262 V296" stroke="var(--ink)" stroke-width="2" marker-end="url(#ar)" />
    <defs><marker id="ar" viewBox="0 0 20 20" refX="18" refY="10" markerWidth="18" markerHeight="18" orient="auto" markerUnits="userSpaceOnUse"><path d="M3 3 L18 10 L3 17" fill="none" stroke="var(--ink)" stroke-width="2" /></marker></defs>
  </UmlCanvas>
  <ul style="line-height: 1.3">
    <li v-click class="rise">Cada capa tiene una responsabilidad, y no resuelve la de otra.</li>
    <li v-click class="rise">Una capa usa a la de abajo, <strong>sin saltear</strong> y sin volver hacia arriba.</li>
    <li v-click class="rise">Seguridad, concurrencia o sesión <strong>atraviesan</strong> todas las capas.</li>
  </ul>
</div>

---

# Las piezas de cada capa

<UmlCanvas :w="1136" :h="480">
  <ArqBox kind="layer" x="0" y="0" :w="1136" :h="100" name="Presentación" tone="blanco" />
  <ArqBox kind="layer" x="0" y="130" :w="1136" :h="100" name="Dominio" tone="blanco" />
  <ArqBox kind="layer" x="0" y="260" :w="1136" :h="100" name="Datos" tone="blanco" />
  <ArqBox v-click="1" id="ctrl" x="320" y="15" :w="300" :h="70" name="Controlador" />
  <ArqBox v-click="2" id="dom" x="320" y="145" :w="300" :h="70" name="Modelo de dominio" />
  <ArqBox v-click="3" id="repo" x="230" y="275" :w="260" :h="70" name="Repositorio" />
  <ArqBox v-click="4" id="prox" x="620" y="275" :w="260" :h="70" name="Cliente / Proxy" />
  <ArqBox v-click="3" id="db" kind="db" x="290" y="392" :w="140" :h="82" name="Base" />
  <ArqBox v-click="4" id="ext" kind="ext" x="635" y="402" :w="230" :h="64" name="Sistema externo" />
  <Rel v-click="2" from="ctrl" to="dom" fromSide="bottom" toSide="top" kind="navigable" />
  <Rel v-click="3" from="dom" to="repo" fromSide="bottom" toSide="top" :fromAt="0.3" kind="navigable" />
  <Rel v-click="4" from="dom" to="prox" fromSide="bottom" toSide="top" :fromAt="0.7" kind="navigable" />
  <Rel v-click="3" from="repo" to="db" fromSide="bottom" toSide="top" kind="navigable" />
  <Rel v-click="4" from="prox" to="ext" fromSide="bottom" toSide="top" kind="navigable" />
</UmlCanvas>

---

# Qué hace cada pieza

<div class="cards c2" style="margin-top: 16px">
  <div v-click class="card rise"><span class="big">Controlador</span>Intermediario entre la presentación y el dominio. Recibe el pedido HTTP, <strong>traduce</strong> los datos al dominio y arma la respuesta.</div>
  <div v-click class="card rise"><span class="big">Repositorio</span>Esconde los detalles de la base de datos: <code>findById</code>, <code>save</code>, <code>delete</code>.</div>
  <div v-click class="card rise"><span class="big">Cliente / Proxy</span>La lógica de comunicación con un sistema externo.</div>
  <div v-click class="card gris rise"><span class="big">DTO</span>Objeto simple, solo con datos, para transportar información entre capas.</div>
</div>

---

# El controlador traduce, no hace de pasamanos

<div class="code-s">

```java
@PostMapping("/carritos/{id}/items")
public CarritoDTO agregar(@PathVariable long id, @RequestBody ItemDTO item) {
    Carrito carrito = carritos.findById(id);
    Producto producto = productos.findById(item.productoId());
    carrito.agregar(producto, item.cantidad());     // la regla vive en el dominio
    carritos.save(carrito);
    return CarritoDTO.de(carrito);
}
```

</div>

<p v-click class="small rise" style="margin-top: 16px; color: var(--ink)">Recibe un <strong>DTO</strong>, consigue los objetos del dominio, le pide al dominio que haga el trabajo y devuelve otro DTO.</p>

<!--
En Diseño por capas 2 aparece la capa de servicios, que saca del controlador la coordinación de repositorios.
-->

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 160"><rect pathLength="1" x="10" y="20" width="130" height="44" rx="4"/><text x="22" y="50" class="s">Repositorio</text><path pathLength="1" d="M140 42 h60"/><ellipse pathLength="1" cx="246" cy="28" rx="40" ry="11"/><path pathLength="1" d="M206 28 v70 q40 20 80 0 v-70"/><rect pathLength="1" x="40" y="104" width="100" height="44" rx="4"/><path pathLength="1" d="M90 104 v-40"/><text x="58" y="134" class="s">Pedido</text></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// dominio y datos</div>

# La regla en el objeto que <span class="r">sabe</span>

<p class="q">Cómo se organiza el dominio y cómo se guardan los datos.</p>

---

# Tres formas de organizar el dominio

<div class="cards c3" style="margin-top: 20px">
  <div v-click class="card gris rise"><span class="big">Transaction Script</span>Un procedimiento por operación con toda su lógica.</div>
  <div v-click class="card gris rise"><span class="big">Table Module</span>Una clase por tabla, con las funciones que operan sobre ella.</div>
  <div v-click class="card rise"><span class="big">Domain Model</span>Objetos que tienen datos <strong>y</strong> comportamiento.</div>
</div>

<p v-click class="lead rise" style="margin-top: 34px">En la cursada y en el TPA se usa <span style="color: var(--rojo)">Domain Model</span>.</p>

---

# La regla vive en el objeto que sabe

<div class="dos" style="margin-top: 8px; align-items: center">
  <div class="code-s">

```java
public class Carrito {
    private List<Item> items;

    public void agregar(Producto p, int cantidad) {
        buscarItem(p).ifPresentOrElse(
            item -> item.sumar(cantidad),
            () -> items.add(new Item(p, cantidad)));
    }
}
```

</div>
  <div style="line-height: 1.3">
    <p v-click class="rise">Si el producto ya está, se suma la cantidad. Si no, se agrega.</p>
    <p v-click class="rise" style="color: var(--muted)">Esa regla no está en el controlador ni en la base: está en <strong>Carrito</strong>.</p>
  </div>
</div>

---

# Datos: dos formas de persistir

<div class="dos" style="margin-top: 6px">
  <div v-click class="rise">
    <h2>Active Record</h2>
    <UmlCanvas :w="520" :h="190">
      <ClassBox x="110" y="0" :w="300" name="Pedido" :attrs="['- fecha: Fecha']" :methods="['+ save()', '+ find(id): Pedido {static}']" tone="gris" />
    </UmlCanvas>
    <p>El propio objeto sabe guardarse y buscarse.</p>
  </div>
  <div v-click class="rise">
    <h2>Data Mapper</h2>
    <UmlCanvas :w="520" :h="190">
      <ClassBox x="0" y="0" :w="200" name="Pedido" :attrs="['- fecha: Fecha']" />
      <ClassBox x="260" y="0" :w="260" name="PedidoRepository" :methods="['+ save(p: Pedido)', '+ findById(id): Pedido']" />
      <Rel from="PedidoRepository" to="Pedido" kind="dependency" fromSide="left" toSide="right" :fromAt="0.4" :toAt="0.4" />
    </UmlCanvas>
    <p>Clases separadas, los <strong>repositorios</strong>, se encargan.</p>
  </div>
</div>

<div v-click class="resp rise" style="margin-top: 14px">En la cursada y en el TPA se usa <strong>Data Mapper</strong>: el dominio no sabe que existe una base de datos.<TpaTag /></div>

---

# Todo junto: una aplicación web

<UmlCanvas :w="1136" :h="460">
  <ArqBox kind="layer" x="0" y="0" :w="1136" :h="100" name="Presentación" tone="blanco" />
  <ArqBox kind="layer" x="0" y="150" :w="1136" :h="140" name="Dominio" tone="blanco" />
  <ArqBox kind="layer" x="0" y="340" :w="1136" :h="110" name="Datos" tone="blanco" />
  <ArqBox id="nav" kind="client" x="260" y="16" :w="210" :h="68" name="Navegador" />
  <ArqBox v-click="1" id="ctrl" x="560" y="16" :w="300" :h="68" name="CarritoController" />
  <ClassBox v-click="2" id="car" x="300" y="170" :w="200" compact name="Carrito" />
  <ClassBox v-click="2" id="ite" x="580" y="170" :w="170" compact name="Item" />
  <ClassBox v-click="2" id="pro" x="830" y="170" :w="220" compact name="Producto" />
  <Rel v-click="2" from="car" to="ite" kind="composition" tm="*" />
  <Rel v-click="2" from="ite" to="pro" kind="navigable" tm="1" />
  <ArqBox v-click="3" id="repo" x="640" y="360" :w="300" :h="70" name="CarritoRepository" />
  <ArqBox v-click="3" id="db" kind="db" x="1000" y="350" :w="130" :h="90" name="Base" />
  <Rel v-click="1" from="nav" to="ctrl" kind="navigable" label="HTTP" :labelDy="-4" />
  <Rel v-click="2" from="ctrl" to="car" fromSide="bottom" toSide="top" :fromAt="0.1" :toAt="0.8" kind="navigable" />
  <Rel v-click="3" from="ctrl" to="repo" fromSide="bottom" toSide="top" :fromAt="0.85" :toAt="0.58" kind="navigable" />
  <Rel v-click="3" from="repo" to="db" kind="navigable" />
</UmlCanvas>

---
layout: error
---

<div class="kicker-mono">›// error frecuente</div>

# El dominio pide datos y escribe en pantalla

<div class="dos">
  <div>
    <Verdict />
    <div class="code-s">

```java
public void confirmar() {
    Scanner in = new Scanner(System.in);
    String cupon = in.nextLine();
    // ...
    System.out.println("Total: " + total);
}
```

</div>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <div class="code-s">

```java
public Decimal confirmar(Cupon cupon) {
    // ...
    return total;
}
```

</div>
    <p class="pie-txt">Los datos <strong>entran como parámetros</strong> y el resultado se devuelve. Mostrarlo es trabajo de la presentación.</p>
  </div>
</div>

---

# Otras señales de capas mezcladas

<ul style="line-height: 1.35; margin-top: 16px">
  <li v-click class="rise">Validar el <strong>formato</strong> de un input (un email, un número) dentro del dominio.</li>
  <li v-click class="rise">Una clase por <strong>actor</strong> con todas sus acciones: <code>Cliente.comprar()</code>, <code>Cliente.verCarrito()</code>…</li>
  <li v-click class="rise">Guardar todo <strong>en memoria</strong>, en listas estáticas, en lugar de usar repositorios.</li>
</ul>

<p v-click class="small rise" style="margin-top: 26px">En la cursada, la seguridad se considera un dominio aparte: no se mezcla con las reglas del negocio.</p>

---
layout: error
---

<div class="kicker-mono">›// en el diagrama de clases</div>

# Las capas también se ven en el diagrama

<div class="dos">
  <div>
    <Verdict />
    <UmlCanvas :w="540" :h="250">
      <ClassBox x="0" y="0" :w="300" name="Cliente" :methods="['+ loguearse()', '+ verCarrito()', '+ comprar()', '+ imprimirTicket()']" />
      <ClassBox x="360" y="40" :w="180" compact name="Pantalla" tone="gris" />
      <Rel from="Cliente" to="Pantalla" kind="navigable" :fromAt="0.35" :toAt="0.5" />
    </UmlCanvas>
    <p class="pie-txt">El actor con todas sus acciones, y la interfaz gráfica adentro del modelo.</p>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <UmlCanvas :w="540" :h="250">
      <ClassBox x="0" y="0" :w="240" name="Carrito" :methods="['+ agregar(p, cant)', '+ total(): Decimal']" />
      <ClassBox x="320" y="0" :w="220" compact name="Item" />
      <ClassBox x="320" y="150" :w="220" compact name="Producto" />
      <Rel from="Carrito" to="Item" kind="composition" :fromAt="0.25" :toAt="0.5" tm="*" />
      <Rel from="Item" to="Producto" fromSide="bottom" toSide="top" kind="navigable" tm="1" />
    </UmlCanvas>
    <p class="pie-txt">Solo el dominio: los objetos del negocio y sus reglas.</p>
  </div>
</div>

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">La arquitectura de tres niveles separa <strong>presentación, lógica y datos</strong>.</li>
  <li v-click class="rise">Dentro de la aplicación, las <strong>capas</strong> reparten responsabilidades: controladores, dominio, repositorios y clientes.</li>
  <li v-click class="rise">El controlador <strong>traduce</strong>; la regla vive en el <strong>objeto que sabe</strong>.</li>
  <li v-click class="rise">El dominio no pide datos por pantalla ni escribe en ella: <strong>no conoce</strong> a la presentación.</li>
</ul>

---

# Referencias

<ul class="refs">
  <li>Fowler, M. <em>Patterns of enterprise application architecture</em>. Addison-Wesley.</li>
  <li>Fowler, M. <em>Presentation domain data layering</em>.</li>
  <li>Fowler, M. <em>Data transfer object</em>.</li>
  <li>Amazon Web Services. <em>Building a three-tier architecture on a budget</em>.</li>
  <li>TypeORM. <em>Active Record vs Data Mapper</em>.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">Cada clase en su capa, y cada regla en el objeto que sabe.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
