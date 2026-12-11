---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: C01 - Presentación, conceptos básicos y UML
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 1: presentación de la cursada, conceptos básicos (recursos, concurrencia, HTTP) y UML.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

<div class="sig">&gt; ddsi --clase 01<span class="cur"></span></div>

# Presentación, conceptos básicos y UML

<div class="sub">Cómo trabajamos, qué condiciona un diseño y cómo se lo comunica</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">La cursada</div><div class="h-q">¿Cómo vamos a trabajar y cómo se aprueba?</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Conceptos básicos</div><div class="h-q">¿Qué condiciona un diseño?</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">UML</div><div class="h-q">¿Cómo se comunica un diseño?</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 90px; transform: rotate(-1.5deg); transform-origin: left; font-size: 48px">Si algo no cierra, frená la clase y preguntá.</p>

<!--
Decilo en serio desde el primer día: las dudas se resuelven en el momento, no después del parcial.
-->

---
layout: divisor
transition: slide-up
---

<div class="num-big">01</div>
<div class="kicker-mono">›// la cursada</div>

# Cómo vamos a trabajar

<p class="q">Quiénes somos, dónde está cada cosa y cómo se aprueba.</p>

---

# El equipo

<div class="cards c3" style="margin-top: 30px">
  <div v-click class="card rise"><span class="big">Docente</span>Ing. Ezequiel J. Sosa</div>
  <div v-click class="card gris rise"><span class="big">Ayudantes</span>Ing. Ignacio Reyes<br>Santino Carrizo</div>
  <div v-click class="card gris rise"><span class="big">Jefe de cátedra</span>Ing. Lucas J. Saclier</div>
</div>

<p v-click class="small rise" style="margin-top: 34px">Sábados de 8:20 a 12:30, presencial. Algunas clases son virtuales: el cronograma lo indica.</p>

---
layout: pregunta
transition: zoom-soft
---

<div class="kicker-mono">›// ahora ustedes</div>

# Cuéntennos de ustedes

<ul style="font-size: 34px; line-height: 1.3; margin-top: 10px">
  <li v-click class="rise">¿Trabajan? ¿De qué?</li>
  <li v-click class="rise">¿Es la primera vez que cursan Diseño?</li>
  <li v-click class="rise">¿Están cursando Sistemas Operativos o Gestión de Datos?</li>
  <li v-click class="rise">¿Qué esperan de la materia?</li>
</ul>

<!--
Antes de la clase se mandó la encuesta de inicio: si ya hay resultados, mostralos acá.
Usá las respuestas para ajustar el repaso de la clase 2 (herencia, interfaces, polimorfismo).
-->

---

# Cada cosa en su lugar

<div class="cards c3" style="margin-top: 26px">
  <div v-click class="card rise"><span class="big">Discord</span>Avisos, consultas y armado de grupos. <strong>Todas las comunicaciones pasan por acá.</strong></div>
  <div v-click class="card rise"><span class="big">Página</span>Cronograma, clases, apuntes, TPA y preparación de parciales.</div>
  <div v-click class="card gris rise"><span class="big">Aula virtual</span>Lo administrativo y los parcialitos teóricos.</div>
</div>

<p v-click class="small rise" style="margin-top: 34px">Una pregunta hecha en Discord la responde el equipo y la lee todo el curso: preguntá ahí antes que por privado.</p>

---
layout: frase
transition: zoom-soft
---

# En esta cursada los cuatrimestres están <span class="r">invertidos</span> respecto de otras.

<p class="bajada">Quien se cambie de curso a mitad de año tiene que ponerse al día con los temas del curso nuevo.</p>

---

# Cómo se evalúa

<div style="display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 26px; margin-top: 26px">
  <div v-click class="card rise"><span class="big">TPA</span>Trabajo práctico anual, en 6 entregas.</div>
  <div v-click class="card gris rise"><span class="big">Primer parcial</span><strong>Teoría:</strong> parcialitos.<br><strong>Práctica:</strong> pre-parciales.</div>
  <div v-click class="card gris rise"><span class="big">Segundo parcial</span><strong>Teoría:</strong> parcialitos.<br><strong>Práctica:</strong> pre-parciales.</div>
</div>

<p v-click class="small rise" style="margin-top: 34px; color: var(--ink)">Los parciales se rinden <strong>en papel y sin IA</strong>. Se pueden usar apuntes escritos a mano por el alumno, no fotocopias ni impresiones de las diapositivas.</p>

---

# Teoría: los parcialitos

<div class="dos" style="margin-top: 20px">
  <ul style="font-size: 32px">
    <li v-click class="rise">Al inicio de algunas clases, en el aula virtual.</li>
    <li v-click class="rise"><strong>10 preguntas</strong> en <strong>20 minutos</strong>.</li>
    <li v-click class="rise">Se aprueban con <strong>5,5</strong>.</li>
    <li v-click class="rise">Para practicar, hay cuestionarios del tema.</li>
  </ul>
  <div v-click class="resp rise" style="font-size: 30px"><strong>Ojo:</strong> no se puede volver a una pregunta anterior y los parcialitos <strong>no se recuperan</strong>. Si no se aprueba la cantidad mínima, se rinde toda la teoría en el parcial.</div>
</div>

---

# Práctica: los pre-parciales

<div class="dos" style="margin-top: 20px">
  <ul style="font-size: 32px">
    <li v-click class="rise">Casos prácticos de un tema, en <strong>2 horas</strong>.</li>
    <li v-click class="rise">Se aprueban con el <strong>60 %</strong> de los puntos.</li>
    <li v-click class="rise">Un pre-parcial aprobado <strong>no se vuelve a rendir</strong> en el parcial.</li>
  </ul>
  <div v-click class="resp rise" style="font-size: 30px">Son una oportunidad <strong>extra</strong>: no consumen instancias de evaluación. Lo que no se aprobó antes, se rinde el día del parcial, tema por tema.</div>
</div>

---

# El trabajo práctico anual

<TpaTag nota="Lo vemos en detalle la próxima clase" />

<div class="hoy" style="margin-top: 30px">
  <div v-click class="rise"><div class="h-n">E1 · E2</div><div class="h-t">Individual</div><div class="h-q">Cada uno arma su parte.</div></div>
  <div v-click class="rise"><div class="h-n">E3 → E6</div><div class="h-t">En grupo</div><div class="h-q">Grupos de 4: se integran las partes.</div></div>
  <div v-click class="rise"><div class="h-n">stack</div><div class="h-t">Java 21</div><div class="h-q">Git y GitHub, IntelliJ IDEA.</div></div>
</div>

<p v-click class="small rise" style="margin-top: 50px; color: var(--ink)">Se puede programar con agentes de IA. Lo que no se puede delegar es <strong>entender, explicar y defender</strong> cómo funciona lo que se entregó.</p>

---
layout: frase
transition: zoom-soft
---

# En el TPA se usa IA. En los parciales, <span class="r">no</span>.

<p class="bajada">Por eso la materia se enfoca en el diseño: es lo que hay que saber hacer en papel.</p>

---

# Cómo se aprueba el TPA

<ul style="font-size: 32px; line-height: 1.3; margin-top: 10px">
  <li v-click class="rise">Cada entrega se aprueba por separado y <strong>no se recupera</strong>.</li>
  <li v-click class="rise">Una entrega es el <strong>código en el repositorio</strong> antes de la fecha límite y su <strong>documentación</strong>.</li>
  <li v-click class="rise">Se desaprueba si falta la documentación, si no funciona el despliegue o los tests pedidos, o si no se participó de la entrega.</li>
</ul>

<!--
Antes de la primera clase, confirmar con el profesor las reglas de 2027: cuántas entregas desaprobadas hacen perder la promoción y cuántas el TPA.
-->

---

# Promoción y final

<div class="dos" style="margin-top: 10px">
  <div v-click class="rise">
    <h2>Promoción</h2>
    <ul style="font-size: 27px">
      <li>Teoría de ambos parciales aprobada.</li>
      <li>Al menos un pre-parcial aprobado por parcial.</li>
      <li>Práctica con <strong>8 y 7</strong> (o 7 y 8) como mínimo.</li>
      <li>Al menos una entrega individual y una grupal del TPA aprobadas.</li>
    </ul>
  </div>
  <div v-click class="rise">
    <h2>Final</h2>
    <ul style="font-size: 27px">
      <li>Teoría de ambos parciales aprobada.</li>
      <li>Práctica con 6 o 7.</li>
      <li>TPA aprobado.</li>
    </ul>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 18px">El régimen completo está en el programa de la materia, en el aula virtual.</p>

<!--
Las condiciones son las de 2026. Confirmarlas con el profesor antes de la clase: en 2027 no hay coloquio y el TPA tiene 6 entregas.
-->

---

# Cómo está ordenado el curso

<div class="hilo">
  <div v-click class="rise"><div class="h-n">marzo · abril</div><div class="h-t">Qué construimos</div><div class="h-q">UML, patrones del TPA, capas, atributos de calidad, monolito y observabilidad.</div></div>
  <div v-click class="rise"><div class="h-n">mayo · julio</div><div class="h-t">Cómo se conecta</div><div class="h-q">Aplicaciones web, integración sincrónica, persistencia y microservicios.</div></div>
  <div v-click class="rise"><div class="h-n">agosto · septiembre</div><div class="h-t">Cómo evoluciona la arquitectura</div><div class="h-q">Integración asincrónica, NoSQL, seguridad e IA.</div></div>
  <div v-click class="rise"><div class="h-n">septiembre · noviembre</div><div class="h-t">Cómo evoluciona el dominio</div><div class="h-q">Principios y patrones de diseño, modelado de dominio.</div></div>
</div>

<!--
Es el hilo de toda la materia: primero se construye una aplicación, después se la conecta con otras, después se hace crecer la arquitectura y por último se refina el dominio.
-->

---
layout: divisor
transition: slide-up
---

<div class="num-big">02</div>
<div class="kicker-mono">›// conceptos básicos</div>

# Lo que condiciona un diseño

<p class="q">Recursos, concurrencia y redes: antes de dibujar la primera clase.</p>

---
layout: pregunta
transition: zoom-soft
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
    <rect x="10" y="10" width="540" height="400" rx="10" fill="#f1efef" stroke="#3b3b3f" stroke-width="3" />
    <text x="30" y="50" class="t-name">Datos del sistema</text>
    <text x="30" y="80" class="t-mem" style="fill:#5a5557">millones de registros</text>
    <g v-click class="rise">
      <rect x="360" y="290" width="160" height="90" rx="8" fill="#fbe9eb" stroke="#b4182d" stroke-width="3.5" />
      <text x="440" y="342" text-anchor="middle" class="t-name">Memoria</text>
    </g>
  </svg>
  <div style="font-size: 31px; line-height: 1.3">
    <p v-click class="rise">En las aplicaciones de esta materia hay <strong>muchos datos</strong>, <strong>reglas complejas</strong> y <strong>muchos pedidos a la vez</strong>.</p>
    <p v-click class="rise">Los datos viven en la base: en memoria se carga solo <strong>lo necesario</strong> para cada operación.</p>
  </div>
</div>

<!--
Fowler las llama aplicaciones empresariales. El "mundo de objetos" que se dibuja en un diagrama nunca está entero en memoria.
-->

---

# Antes de diseñar, preguntar

<ul style="font-size: 36px; line-height: 1.35; margin-top: 14px">
  <li v-click class="rise">¿La demanda es <strong>constante</strong> o tiene <strong>picos</strong> en ciertos días u horas?</li>
  <li v-click class="rise">¿La aplicación necesita más <strong>procesamiento</strong>, más <strong>memoria</strong> o ambas?</li>
  <li v-click class="rise">¿El <strong>tiempo de respuesta</strong> es crítico o puede demorarse?</li>
</ul>

<p v-click class="small rise" style="margin-top: 30px">Las respuestas cambian el diseño: lo retomamos en la clase de atributos de calidad.</p>

---
layout: frase
transition: zoom-soft
---

# Toda abstracción no trivial, en algún grado, <span class="r">tiene fugas</span>.

<p class="bajada">Joel Spolsky, «The Law of Leaky Abstractions». Una base de datos, una red o un framework esconden detalles, hasta que fallan o se vuelven lentos.</p>

---

# Concurrencia: dos usuarios, un solo producto

<div style="display: grid; grid-template-columns: 760px 1fr; gap: 30px; align-items: start">
  <SeqDiagram
    :w="760" :rowH="64"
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
  <div style="font-size: 29px; line-height: 1.3">
    <p v-click="7" class="rise">Los dos vieron stock disponible y los dos compraron: <strong>se vendió dos veces el mismo producto</strong>.</p>
    <p v-click="8" class="rise" style="color: var(--muted); font-size: 26px">Cada operación sola es correcta. El problema aparece cuando se intercalan.</p>
  </div>
</div>

<!--
Avanzá mensaje por mensaje y preguntá antes del último clic qué va a pasar con el stock.
Las transacciones, que resuelven esto, se ven en la clase de persistencia relacional.
-->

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

<ul v-click class="rise" style="font-size: 28px; margin-top: 18px">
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
layout: divisor
transition: slide-up
---

<div class="num-big">03</div>
<div class="kicker-mono">›// uml</div>

# Cómo se comunica un diseño

<p class="q">Cuatro diagramas para contar el mismo sistema.</p>

---

# Hoy vemos cuatro diagramas

<div class="hoy" style="grid-template-columns: repeat(4, 1fr)">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Clases</div><div class="h-q">¿Qué hay y cómo se relaciona?</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Objetos</div><div class="h-q">¿Cómo está el sistema ahora?</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Secuencia</div><div class="h-q">¿Qué pasa y en qué orden?</div></div>
  <div v-click class="rise"><div class="h-n">04</div><div class="h-t">Despliegue</div><div class="h-q">¿Dónde corre cada parte?</div></div>
</div>

---
layout: frase
transition: zoom-soft
---

# UML es un lenguaje común para <span class="r">comunicar un diseño</span>.

<p class="bajada">Cada diagrama muestra una vista distinta del mismo sistema.</p>

---
layout: pregunta
transition: zoom-soft
---

<div class="kicker-mono">›// pensalo con el de al lado</div>

# ¿Alcanza un solo diagrama para explicar un sistema entero?

<div v-click class="resp rise"><strong>No.</strong> Se usan varios, y tienen que ser consistentes entre sí y con el código.</div>

<!--
Dales 20 o 30 segundos antes de revelar la respuesta.
Si nadie contesta, pedí que lo charlen de a dos y preguntá a una mesa cualquiera.
-->

---
transition: slide-up
---

# Dos familias de diagramas

<div class="fam" style="display: grid; grid-template-columns: 1fr 1fr; gap: 52px">
  <div>
    <h2>Estructurales</h2>
    <p class="fam-q">¿Qué hay? Una foto del sistema.</p>
    <ul>
      <li :class="{ usado: $clicks >= 1 }">Clases</li>
      <li :class="{ usado: $clicks >= 1 }">Objetos</li>
      <li>Componentes</li>
      <li :class="{ usado: $clicks >= 1 }">Despliegue</li>
      <li>Paquetes</li>
    </ul>
  </div>
  <div class="der">
    <h2>De comportamiento</h2>
    <p class="fam-q">¿Qué pasa? La película del sistema.</p>
    <ul>
      <li :class="{ usado: $clicks >= 1 }">Secuencia</li>
      <li>Comunicación</li>
      <li>Actividad</li>
      <li>Casos de uso</li>
    </ul>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 20px">En rojo, los que se usan en el primer cuatrimestre.</p>

---
layout: divisor
transition: slide-up
---

<div class="num-big">01</div>
<div class="kicker-mono">›// estructura</div>

# Diagrama de clases

<p class="q">¿Qué elementos hay y cómo se relacionan?</p>

---

# Una clase, tres compartimentos

<div style="display: grid; grid-template-columns: 600px 1fr; gap: 40px; align-items: center">
  <UmlCanvas :w="440" :h="290">
    <ClassBox x="44" y="10" :w="390" name="Pedido"
      :attrs="['- fecha: Fecha', '- estado: Estado', '- cliente: Cliente']"
      :methods="['+ calcularTotal(): Decimal', '+ confirmar(): void']" />
    <g v-click="1"><rect x="44" y="10" width="390" height="56" fill="#b4182d" opacity=".18" /><circle cx="20" cy="38" r="17" fill="#b4182d" /><text x="20" y="46" text-anchor="middle" style="fill:#fff;font-size:24px;font-weight:700">1</text></g>
    <g v-click="2"><rect x="44" y="66" width="390" height="118" fill="#b4182d" opacity=".18" /><circle cx="20" cy="125" r="17" fill="#b4182d" /><text x="20" y="133" text-anchor="middle" style="fill:#fff;font-size:24px;font-weight:700">2</text></g>
    <g v-click="3"><rect x="44" y="184" width="390" height="84" fill="#b4182d" opacity=".18" /><circle cx="20" cy="226" r="17" fill="#b4182d" /><text x="20" y="234" text-anchor="middle" style="fill:#fff;font-size:24px;font-weight:700">3</text></g>
  </UmlCanvas>
  <div style="font-size: 33px; line-height: 1.3">
    <p v-click="1" class="rise"><span class="nb">1</span><strong>Nombre</strong> de la clase</p>
    <p v-click="2" class="rise"><span class="nb">2</span><strong>Atributos:</strong> lo que la clase sabe</p>
    <p v-click="3" class="rise"><span class="nb">3</span><strong>Métodos:</strong> lo que la clase hace</p>
    <p v-click="4" class="rise" style="margin-top: 30px; color: var(--muted); font-size: 28px">Visibilidad: <code>+</code> pública, <code>-</code> privada, <code>#</code> protegida</p>
  </div>
</div>

---

# Tres marcas que cambian el significado

<UmlCanvas :w="1136" :h="170">
  <g v-click="1"><ClassBox x="0" y="4" :w="356" name="MedioDePago" stereotype="interface" :methods="['+ pagar(monto): Boolean']" /></g>
  <g v-click="2"><ClassBox x="390" y="4" :w="356" name="Persona" abstract :attrs="['- nombre: String']" :methods="['+ presentarse(): String']" /></g>
  <g v-click="3"><ClassBox x="780" y="4" :w="356" name="Tienda" :attrs="['- cantidad: Entero {static}']" :methods="['+ abrir(): void {static}']" /></g>
</UmlCanvas>

<div style="display: grid; grid-template-columns: repeat(3, 356px); gap: 34px; font-size: 29px; line-height: 1.3; margin-top: 18px">
  <p v-click="1" class="rise"><strong>Interfaz.</strong> Define qué se puede hacer, sin decir cómo.</p>
  <p v-click="2" class="rise"><strong>Abstracta.</strong> Nombre en cursiva: no se instancia.</p>
  <p v-click="3" class="rise"><strong>Estática.</strong> Subrayado: pertenece a la clase y no a cada objeto.</p>
</div>

---
transition: zoom-soft
---

# Asociación, agregación y composición

<div v-for="r in 3" :key="r" v-click class="from-left" style="display: grid; grid-template-columns: 560px 1fr; gap: 30px; align-items: center; margin-bottom: 46px; font-size: 34px; line-height: 1.3">
  <UmlCanvas v-if="r === 1" :w="560" :h="86">
    <ClassBox x="0" y="12" :w="210" compact name="Cliente" />
    <ClassBox x="350" y="12" :w="210" compact name="Pedido" />
    <Rel from="Cliente" to="Pedido" fm="1" tm="*" />
  </UmlCanvas>
  <UmlCanvas v-else-if="r === 2" :w="560" :h="86">
    <ClassBox x="0" y="12" :w="210" compact name="Catálogo" />
    <ClassBox x="350" y="12" :w="210" compact name="Producto" />
    <Rel from="Catálogo" to="Producto" kind="aggregation" tm="*" />
  </UmlCanvas>
  <UmlCanvas v-else :w="560" :h="86">
    <ClassBox x="0" y="12" :w="210" compact name="Pedido" />
    <ClassBox x="350" y="12" :w="210" compact name="LíneaDePedido" />
    <Rel from="Pedido" to="LíneaDePedido" kind="composition" tm="*" />
  </UmlCanvas>
  <div v-if="r === 1"><strong>Asociación.</strong> Un objeto conoce a otro y puede enviarle mensajes.</div>
  <div v-else-if="r === 2"><strong>Agregación.</strong> Todo y partes: las partes existen sin el todo.</div>
  <div v-else><strong>Composición.</strong> Todo y partes: la parte no existe sin el todo.</div>
</div>

---
layout: pregunta
transition: zoom-soft
---

<div class="kicker-mono">›// ¿agregación o composición?</div>

# Se borra un Pedido. ¿Qué pasa con sus líneas?

<div v-click class="resp rise"><strong>Desaparecen con él.</strong> La línea no existe sin su pedido: composición.</div>

<div v-click class="resp rise">Si se borra el Catálogo, los Productos siguen existiendo: agregación.</div>

<!--
Antes de revelar, preguntá: ¿una línea de pedido tiene sentido sola?
Después del segundo clic, volvé a la diapositiva anterior si hace falta para señalar los rombos.
-->

---

# Herencia, realización y dependencia

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 36px">
  <div v-click class="rise">
    <UmlCanvas :w="340" :h="270">
      <ClassBox x="75" y="6" :w="190" compact name="Persona" />
      <ClassBox x="75" y="196" :w="190" compact name="Empleado" />
      <Rel from="Empleado" to="Persona" fromSide="top" toSide="bottom" kind="generalization" />
    </UmlCanvas>
    <p style="font-size: 29px; line-height: 1.3; margin-top: 12px"><strong>Generalización.</strong> «Es un»: la subclase hereda de la superclase.</p>
  </div>
  <div v-click class="rise">
    <UmlCanvas :w="340" :h="270">
      <ClassBox x="75" y="6" :w="190" compact name="MedioDePago" />
      <ClassBox x="75" y="196" :w="190" compact name="Tarjeta" />
      <Rel from="Tarjeta" to="MedioDePago" fromSide="top" toSide="bottom" kind="realization" />
    </UmlCanvas>
    <p style="font-size: 29px; line-height: 1.3; margin-top: 12px"><strong>Realización.</strong> La clase implementa una interfaz.</p>
  </div>
  <div v-click class="rise">
    <UmlCanvas :w="340" :h="270">
      <ClassBox x="75" y="6" :w="190" compact name="Pedido" />
      <ClassBox x="75" y="196" :w="190" compact name="Correo" />
      <Rel from="Pedido" to="Correo" fromSide="bottom" toSide="top" kind="dependency" />
    </UmlCanvas>
    <p style="font-size: 29px; line-height: 1.3; margin-top: 12px"><strong>Dependencia.</strong> Una clase usa a otra de forma transitoria.</p>
  </div>
</div>

---
transition: slide-left
---

# Multiplicidad: leela de los dos lados

<div style="display: grid; grid-template-columns: 560px 1fr; gap: 56px; align-items: start">
  <div>
    <UmlCanvas :w="560" :h="90">
      <ClassBox x="0" y="14" :w="210" compact name="Cliente" />
      <ClassBox x="350" y="14" :w="210" compact name="Pedido" />
      <Rel from="Cliente" to="Pedido" :kind="$clicks >= 3 ? 'navigable' : 'association'" fm="1" tm="*" />
    </UmlCanvas>
    <div style="font-size: 30px; line-height: 1.3; margin-top: 22px">
      <p v-click="1" class="rise"><strong>¿Un Pedido puede existir sin Cliente?</strong><br>No: el <code>1</code> de ese lado lo impide.</p>
      <p v-click="2" class="rise"><strong>¿Un Cliente puede no tener Pedidos?</strong><br>Sí: el <code>*</code> incluye el cero.</p>
      <p v-click="3" class="rise" style="color: var(--muted); font-size: 27px">Con flecha se indica la navegabilidad: del Cliente se llega a sus Pedidos.</p>
    </div>
  </div>
  <table>
    <tr><th>Notación</th><th>Significa</th></tr>
    <tr><td><code>1</code></td><td>exactamente uno</td></tr>
    <tr><td><code>0..1</code></td><td>cero o uno</td></tr>
    <tr><td><code>*</code></td><td>cero o muchos</td></tr>
    <tr><td><code>1..*</code></td><td>uno o muchos</td></tr>
  </table>
</div>

<!--
Nombrá una clase, ubicate en ella y leé el número que está del otro lado de la línea.
Pedí que alguien lea en voz alta el sentido contrario antes de seguir.
-->

---
layout: error
transition: slide-left
---

<div class="kicker-mono">›// error frecuente</div>

# Multiplicidades al revés

<div class="dos">
  <div>
    <Verdict />
    <UmlCanvas :w="540" :h="96">
      <ClassBox x="0" y="14" :w="190" compact name="Cliente" />
      <ClassBox x="350" y="14" :w="190" compact name="Pedido" />
      <Rel from="Cliente" to="Pedido" fm="*" tm="1" />
    </UmlCanvas>
    <p class="pie-txt">Se lee: un Pedido tiene <strong>muchos Clientes</strong> y un Cliente tiene <strong>un solo Pedido</strong>.</p>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <UmlCanvas :w="540" :h="96">
      <ClassBox x="0" y="14" :w="190" compact name="Cliente" />
      <ClassBox x="350" y="14" :w="190" compact name="Pedido" />
      <Rel from="Cliente" to="Pedido" fm="1" tm="*" />
    </UmlCanvas>
    <p class="pie-txt">Un Cliente tiene <strong>muchos Pedidos</strong> y cada Pedido pertenece a <strong>un solo Cliente</strong>.</p>
  </div>
</div>

<p v-click class="pie-txt" style="margin-top: 34px; color: var(--muted)">Para chequearlo: pararse en una clase y mirar el número que está del <strong>otro</strong> extremo de la línea.</p>

---

# Casos particulares

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px">
  <div v-click class="rise">
    <UmlCanvas :w="520" :h="190">
      <ClassBox x="30" y="12" :w="240" name="Empleado" :attrs="['- nombre: String']" />
      <Rel from="Empleado" to="Empleado" fromSide="right" toSide="right" :fromAt="0.22" :toAt="0.78" :via="[[360, 40],[360, 110]]" fm="0..1" tm="*" />
      <text x="375" y="82" class="t-lbl halo" style="font-style:italic">dirige a</text>
      <text x="375" y="82" class="t-lbl" style="font-style:italic">dirige a</text>
    </UmlCanvas>
    <p style="font-size: 30px; margin-top: 14px">Una clase puede relacionarse <strong>consigo misma</strong>.</p>
  </div>
  <div v-click class="rise">
    <UmlCanvas :w="520" :h="190">
      <ClassBox x="0" y="12" :w="160" name="Persona" />
      <ClassBox x="360" y="12" :w="160" name="Auto" />
      <Rel from="Persona" to="Auto" :fromAt="0.25" :toAt="0.25" label="es dueña de" />
      <Rel from="Persona" to="Auto" :fromAt="0.75" :toAt="0.75" label="conduce" />
    </UmlCanvas>
    <p style="font-size: 30px; margin-top: 14px">Puede haber <strong>más de una relación</strong> entre dos clases. En ese caso predomina la más fuerte.</p>
  </div>
</div>

---
transition: zoom-soft
---

# Todo junto: un pedido en una tienda

<TpaTag nota="Así se arma un diagrama de dominio en el TPA" />

<UmlCanvas :w="1136" :h="470">
  <ClassBox v-click x="0" y="0" :w="230" name="Cliente" :attrs="['- nombre: String', '- email: String']" />
  <ClassBox v-click x="330" y="0" :w="340" name="Pedido" :attrs="['- fecha: Fecha', '- estado: Estado']" :methods="['+ calcularTotal(): Decimal']" />
  <Rel v-click from="Cliente" to="Pedido" :toAt="0.43" label="realiza" :labelDy="44" fm="1" tm="*" />
  <ClassBox v-click x="330" y="290" :w="340" name="LíneaDePedido" :attrs="['- cantidad: Entero']" :methods="['+ subtotal(): Decimal']" />
  <Rel v-click from="Pedido" to="LíneaDePedido" fromSide="bottom" toSide="top" kind="composition" tm="*" />
  <ClassBox v-click x="0" y="290" :w="230" name="Producto" :attrs="['- nombre: String', '- precio: Decimal']" />
  <Rel v-click from="LíneaDePedido" to="Producto" fromSide="left" toSide="right" :toAt="0.48" kind="navigable" fm="*" tm="1" />
  <ClassBox v-click x="806" y="0" :w="330" name="MedioDePago" stereotype="interface" :methods="['+ pagar(monto): Boolean']" />
  <Rel v-click from="Pedido" to="MedioDePago" :toAt="0.6" kind="navigable" label="paga con" :labelDy="44" tm="1" />
  <ClassBox v-click x="790" y="290" :w="200" name="Tarjeta" :attrs="['- titular: String']" />
  <ClassBox v-click x="1010" y="290" :w="126" name="Efectivo" />
  <Rel v-click from="Tarjeta" to="MedioDePago" fromSide="top" toSide="bottom" :toAt="0.25" kind="realization" />
  <Rel v-click from="Efectivo" to="MedioDePago" fromSide="top" toSide="bottom" :toAt="0.81" kind="realization" />
</UmlCanvas>

---
transition: slide-up
---

<div class="kicker-mono">›// encontrá los errores</div>

# Este diagrama tiene tres errores

<UmlCanvas :w="1136" :h="346">
  <ClassBox x="40" y="10" :w="290" name="Pedido" :attrs="['fecha: Fecha']" :methods="['+ calcularTotal(): Decimal']" />
  <ClassBox x="470" y="10" :w="280" name="LíneaDePedido" :attrs="['- cantidad: Entero']" />
  <Rel from="LíneaDePedido" to="Pedido" fromSide="left" toSide="right" :fromAt="0.6" kind="composition" fm="*" tm="1" />
  <ClassBox x="840" y="10" :w="296" name="MedioDePago" stereotype="interface" :methods="['+ pagar(monto): Boolean']" />
  <ClassBox x="840" y="236" :w="296" name="Tarjeta" :attrs="['- titular: String']" />
  <Rel from="Tarjeta" to="MedioDePago" fromSide="top" toSide="bottom" kind="generalization" />
  <g v-click="1"><circle cx="14" cy="86" r="15" fill="#b4182d" /><text x="14" y="94" text-anchor="middle" style="fill:#fff;font-size:21px;font-weight:700">1</text></g>
  <g v-click="2"><circle cx="452" cy="38" r="15" fill="#b4182d" /><text x="452" y="46" text-anchor="middle" style="fill:#fff;font-size:21px;font-weight:700">2</text></g>
  <g v-click="3"><circle cx="1052" cy="200" r="15" fill="#b4182d" /><text x="1052" y="208" text-anchor="middle" style="fill:#fff;font-size:21px;font-weight:700">3</text></g>
</UmlCanvas>

<div style="font-size: 28px; line-height: 1.32">
  <p v-click="1" class="rise" style="margin: 0 0 6px"><span class="nb">1</span>El atributo <code>fecha</code> no tiene <strong>visibilidad</strong>.</p>
  <p v-click="2" class="rise" style="margin: 0 0 6px"><span class="nb">2</span>El rombo de la composición va del lado del <strong>todo</strong>, no de la parte.</p>
  <p v-click="3" class="rise" style="margin: 0"><span class="nb">3</span>La realización de una interfaz se dibuja con línea <strong>discontinua</strong>.</p>
</div>

<!--
Dales un minuto para buscar los errores antes de hacer el primer clic.
Pedí que pasen al pizarrón a marcar uno cada uno.
-->

---
layout: divisor
transition: slide-up
---

<div class="num-big">02</div>
<div class="kicker-mono">›// estructura</div>

# Diagrama de objetos

<p class="q">¿Cómo está el sistema en este instante?</p>

---

# Dibujá la foto en el pizarrón

<div style="display: grid; grid-template-columns: 430px 1fr; gap: 50px; align-items: start">
  <div>
    <UmlCanvas :w="430" :h="270">
      <ClassBox x="110" y="6" :w="210" compact name="Cliente" />
      <ClassBox x="110" y="200" :w="210" compact name="Pedido" />
      <Rel from="Cliente" to="Pedido" fromSide="bottom" toSide="top" fm="1" tm="*" />
    </UmlCanvas>
    <p style="font-size: 31px; line-height: 1.3; margin-top: 18px">Ana hizo <strong>dos pedidos</strong>: uno el 12/03 y otro el 14/03.</p>
    <p style="font-size: 27px; color: var(--muted)">¿Cómo queda el diagrama de objetos?</p>
  </div>
  <div style="position: relative; min-height: 380px">
    <div v-show="$clicks < 1" style="border: 4px dashed #b9b2b4; border-radius: 14px; height: 380px; display: flex; align-items: center; justify-content: center; color: #8d8789; font-size: 30px">Tu turno</div>
    <div v-click class="rise" style="position: absolute; left: 0; top: 0; width: 100%">
      <UmlCanvas :w="620" :h="340">
        <ClassBox x="180" y="0" :w="260" obj name="ana: Cliente" :attrs="['nombre = &quot;Ana&quot;']" />
        <ClassBox x="0" y="212" :w="290" obj name="p1: Pedido" :attrs="['fecha = 12/03']" />
        <ClassBox x="330" y="212" :w="290" obj name="p2: Pedido" :attrs="['fecha = 14/03']" />
        <Rel from="ana: Cliente" to="p1: Pedido" fromSide="bottom" toSide="top" :fromAt="0.3" :toAt="0.5" kind="link" />
        <Rel from="ana: Cliente" to="p2: Pedido" fromSide="bottom" toSide="top" :fromAt="0.7" :toAt="0.5" kind="link" />
      </UmlCanvas>
    </div>
  </div>
</div>

<!--
Dejá el cuadro vacío y pedí a alguien que pase al pizarrón.
Fijate si escribe el nombre de la clase subrayado y los valores concretos de los atributos.
-->

---
transition: slide-up
---

# Una foto del sistema en un instante

<UmlCanvas :w="1136" :h="506">
  <ClassBox v-click x="0" y="0" :w="270" obj name="ana: Cliente" :attrs="['nombre = &quot;Ana&quot;']" />
  <ClassBox v-click x="370" y="0" :w="330" obj name="pedido1: Pedido" :attrs="['fecha = 12/03', 'estado = PENDIENTE']" />
  <Rel v-click from="ana: Cliente" to="pedido1: Pedido" :toAt="0.38" kind="link" label="realiza" />
  <ClassBox v-click x="190" y="210" :w="330" obj name="l1: LíneaDePedido" :attrs="['cantidad = 2']" />
  <ClassBox v-click x="560" y="210" :w="330" obj name="l2: LíneaDePedido" :attrs="['cantidad = 1']" />
  <Rel v-click from="pedido1: Pedido" to="l1: LíneaDePedido" fromSide="bottom" toSide="top" :fromAt="0.3" :toAt="0.85" kind="link" />
  <Rel v-click from="pedido1: Pedido" to="l2: LíneaDePedido" fromSide="bottom" toSide="top" :fromAt="0.7" :toAt="0.12" kind="link" />
  <ClassBox v-click x="190" y="350" :w="330" obj name="p1: Producto" :attrs="['nombre = &quot;Teclado&quot;', 'precio = 18000']" />
  <ClassBox v-click x="560" y="350" :w="330" obj name="p2: Producto" :attrs="['nombre = &quot;Mouse&quot;', 'precio = 9500']" />
  <Rel v-click from="l1: LíneaDePedido" to="p1: Producto" fromSide="bottom" toSide="top" kind="link" />
  <Rel v-click from="l2: LíneaDePedido" to="p2: Producto" fromSide="bottom" toSide="top" kind="link" />
  <ClassBox v-click x="860" y="17" :w="276" obj name="t1: Tarjeta" :attrs="['titular = &quot;Ana&quot;']" />
  <Rel v-click from="pedido1: Pedido" to="t1: Tarjeta" kind="link" label="paga con" />
</UmlCanvas>

---
layout: divisor
transition: slide-up
---

<div class="num-big">03</div>
<div class="kicker-mono">›// comportamiento</div>

# Diagrama de secuencia

<p class="q">¿Qué pasa, y en qué orden?</p>

---

# Un mismo caso de uso, dos niveles

<div style="display: grid; grid-template-columns: 1fr 1fr; gap: 40px; align-items: start">
  <div v-click class="rise">
    <div class="kicker-mono" style="margin-bottom: 4px">›// nivel dominio</div>
    <SeqDiagram
      :w="540" :rowH="62"
      :participants="[
        { id: 'c', label: 'Cliente', actor: true },
        { id: 'p', label: ':Pedido' },
        { id: 'l', label: ':Producto' },
      ]"
      :messages="[
        { from: 'c', to: 'p', text: 'confirmar()' },
        { from: 'p', to: 'l', text: 'precio()' },
        { from: 'l', to: 'p', text: 'monto', kind: 'return' },
      ]"
      :activations="[{ p: 'p', from: 0, to: 2 }, { p: 'l', from: 1, to: 2 }]"
      :startClick="-100"
    />
  </div>
  <div v-click class="rise">
    <div class="kicker-mono" style="margin-bottom: 4px">›// nivel servicios</div>
    <SeqDiagram
      :w="540" :rowH="62"
      :participants="[
        { id: 'c', label: 'Cliente', actor: true },
        { id: 's', label: ':Pedidos' },
        { id: 'g', label: ':Pagos' },
      ]"
      :messages="[
        { from: 'c', to: 's', text: 'confirmar(id)' },
        { from: 's', to: 'g', text: 'cobrar(monto)' },
        { from: 'g', to: 's', text: 'resultado', kind: 'return' },
      ]"
      :activations="[{ p: 's', from: 0, to: 2 }, { p: 'g', from: 1, to: 2 }]"
      :startClick="-100"
    />
  </div>
</div>

<p v-click class="small rise" style="margin-top: 14px; font-size: 30px; color: var(--ink)">El enunciado indica a cuál se refiere. Si pide <strong>servicios</strong>, no se diagraman objetos del dominio.</p>

<!--
Remarcá que son dos preguntas distintas: qué objetos colaboran, o qué servicios se llaman entre sí.
En parciales ya se pidió a nivel servicios y se respondió con objetos del dominio.
-->

---
transition: slide-left
---

# Anatomía de un diagrama de secuencia

<div style="display: grid; grid-template-columns: 700px 1fr; gap: 36px; align-items: start">
  <SeqDiagram
    :w="760" :rowH="62"
    :participants="[
      { id: 'c', label: 'Cliente', actor: true },
      { id: 'p', label: ':Pedido' },
      { id: 'm', label: ':Correo' },
      { id: 'e', label: ':Envío' },
    ]"
    :messages="[
      { from: 'c', to: 'p', text: 'confirmar()' },
      { from: 'p', to: 'p', text: 'calcularTotal()' },
      { from: 'p', to: 'm', text: 'enviar(mail)', kind: 'async' },
      { from: 'p', to: 'e', text: '', kind: 'create' },
      { from: 'p', to: 'e', text: 'cancelar()', destroy: true },
      { from: 'p', to: 'c', text: 'confirmado', kind: 'return' },
    ]"
    :activations="[{ p: 'p', from: 0, to: 5 }]"
  />
  <ul style="font-size: 31px; line-height: 1.25; padding-top: 6px">
    <li v-click="1" class="rise"><strong>Sincrónico:</strong> espera la respuesta</li>
    <li v-click="2" class="rise"><strong>Mensaje a sí mismo</strong></li>
    <li v-click="3" class="rise"><strong>Asincrónico:</strong> no espera</li>
    <li v-click="4" class="rise"><strong>Creación</strong> de un objeto</li>
    <li v-click="5" class="rise"><strong>Destrucción:</strong> una X</li>
    <li v-click="6" class="rise"><strong>Retorno:</strong> línea punteada</li>
  </ul>
</div>

---
layout: error
transition: slide-left
---

<div class="kicker-mono">›// error frecuente</div>

# Lo asincrónico, dibujado como sincrónico

<div class="dos">
  <div>
    <Verdict />
    <SeqDiagram
      :w="540" :rowH="48"
      :participants="[
        { id: 'c', label: 'Cliente', actor: true },
        { id: 'p', label: ':Pedido' },
        { id: 'm', label: ':Correo' },
      ]"
      :messages="[
        { from: 'c', to: 'p', text: 'confirmar()' },
        { from: 'p', to: 'm', text: 'enviar(mail)' },
        { from: 'm', to: 'p', text: 'ok', kind: 'return' },
        { from: 'p', to: 'c', text: 'confirmado', kind: 'return' },
      ]"
      :activations="[{ p: 'p', from: 0, to: 3 }, { p: 'm', from: 1, to: 2 }]"
      :startClick="-100"
    />
    <p class="pie-txt">El Pedido queda <strong>esperando</strong> al Correo para responder.</p>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <SeqDiagram
      :w="540" :rowH="48"
      :participants="[
        { id: 'c', label: 'Cliente', actor: true },
        { id: 'p', label: ':Pedido' },
        { id: 'm', label: ':Correo' },
      ]"
      :messages="[
        { from: 'c', to: 'p', text: 'confirmar()' },
        { from: 'p', to: 'm', text: 'enviar(mail)', kind: 'async' },
        { from: 'p', to: 'c', text: 'confirmado', kind: 'return' },
      ]"
      :activations="[{ p: 'p', from: 0, to: 2 }]"
      :startClick="-100"
    />
    <p class="pie-txt">Si no se espera la respuesta: <strong>punta abierta</strong> y sin retorno.</p>
  </div>
</div>

<!--
Mostrá primero el diagrama de la izquierda y preguntá si el Pedido tiene que esperar al Correo.
El asincronismo se retoma con más detalle en la clase de arquitecturas asincrónicas.
-->

---
transition: slide-left
---

# Ejemplo: confirmar un pedido

<TpaTag nota="Los diagramas de secuencia también se piden en el TPA" />

<div style="max-width: 760px; margin: 0 auto">
  <SeqDiagram
    :w="860" :rowH="80"
    :participants="[
      { id: 'c', label: 'Cliente', actor: true },
      { id: 'p', label: ':Pedido' },
      { id: 'l', label: ':LíneaDePedido' },
      { id: 'm', label: ':MedioDePago' },
    ]"
    :messages="[
      { from: 'c', to: 'p', text: 'confirmar()' },
      { from: 'p', to: 'l', text: 'subtotal()' },
      { from: 'l', to: 'p', text: 'monto', kind: 'return' },
      { from: 'p', to: 'm', text: 'pagar(total)' },
      { from: 'm', to: 'p', text: 'true', kind: 'return' },
    ]"
    :activations="[{ p: 'p', from: 0, to: 4 }, { p: 'l', from: 1, to: 2 }, { p: 'm', from: 3, to: 4 }]"
    :fragments="[{ op: 'loop', guard: '[por cada línea]', from: 1, to: 2, p1: 'p', p2: 'l' }]"
  />
</div>

---
layout: error
transition: slide-left
---

<div class="kicker-mono">›// error frecuente</div>

# Parámetros vacíos y datos que salen de la nada

<div class="dos">
  <div>
    <Verdict />
    <SeqDiagram
      :w="560" :rowH="50" :labelSize="22"
      :participants="[
        { id: 'c', label: 'Cliente', actor: true },
        { id: 'p', label: ':Pedido' },
        { id: 'm', label: ':MedioDePago' },
      ]"
      :messages="[
        { from: 'c', to: 'p', text: 'confirmar()' },
        { from: 'p', to: 'm', text: 'pagar()' },
        { from: 'm', to: 'p', text: 'true', kind: 'return' },
      ]"
      :activations="[{ p: 'p', from: 0, to: 2 }, { p: 'm', from: 1, to: 2 }]"
      :startClick="-100"
    />
    <p class="pie-txt"><span class="nb">1</span><code>pagar()</code>: ¿cuánto se paga?</p>
  </div>
  <div v-click class="rise">
    <Verdict ok />
    <SeqDiagram
      :w="560" :rowH="58" :labelSize="22"
      :participants="[
        { id: 'c', label: 'Cliente', actor: true },
        { id: 'p', label: ':Pedido' },
        { id: 'm', label: ':MedioDePago' },
      ]"
      :messages="[
        { from: 'c', to: 'p', text: 'confirmar()' },
        { from: 'p', to: 'p', text: 'calcularTotal()' },
        { from: 'p', to: 'm', text: 'pagar(total)' },
        { from: 'm', to: 'p', text: 'true', kind: 'return' },
      ]"
      :activations="[{ p: 'p', from: 0, to: 3 }, { p: 'm', from: 2, to: 3 }]"
      :startClick="-100"
    />
    <p class="pie-txt"><span class="nb">2</span>Cada dato se <strong>obtiene antes</strong> de usarlo.</p>
  </div>
</div>

<!--
Si en tu diagrama aparece un valor, preguntate de dónde sale: del enunciado, de otro objeto o de la base de datos.
Los parámetros nunca se dejan vacíos si el método necesita un dato.
-->

---
layout: divisor
transition: slide-up
---

<div class="num-big">04</div>
<div class="kicker-mono">›// estructura</div>

# Diagrama de despliegue

<p class="q">¿En qué infraestructura corre cada parte del sistema?</p>

---

# Una solución son varias aplicaciones

<ul style="font-size: 34px; line-height: 1.35; margin-top: 10px">
  <li v-click class="rise">No hay un estándar universal para comunicar una solución completa.</li>
  <li v-click class="rise">Los más usados: <strong>UML</strong>, el <strong>modelo C4</strong> y los diagramas escritos como código.</li>
  <li v-click class="rise">En la cursada usamos UML, <strong>con algunas libertades</strong> que vamos a ir marcando.</li>
</ul>

---

# Nodos y componentes

<div style="display: grid; grid-template-columns: 560px 1fr; gap: 40px; align-items: center">
  <UmlCanvas :w="560" :h="330">
    <ArqBox kind="node" x="40" y="40" :w="490" :h="270" name="Servidor" sub="«device»" />
    <g v-click="2"><ArqBox x="90" y="150" :w="400" :h="100" name="Aplicación de pedidos" /></g>
    <g v-click="1"><circle cx="18" cy="70" r="17" fill="#b4182d" /><text x="18" y="78" text-anchor="middle" style="fill:#fff;font-size:22px;font-weight:700">1</text></g>
    <g v-click="2"><circle cx="66" cy="200" r="17" fill="#b4182d" /><text x="66" y="208" text-anchor="middle" style="fill:#fff;font-size:22px;font-weight:700">2</text></g>
  </UmlCanvas>
  <div style="font-size: 31px; line-height: 1.3">
    <p v-click="1" class="rise"><span class="nb">1</span><strong>Nodo:</strong> infraestructura con capacidad de procesamiento, memoria y disco. Se dibuja como una caja 3D.</p>
    <p v-click="2" class="rise"><span class="nb">2</span><strong>Componente:</strong> software con su propio ciclo de vida, por ejemplo una aplicación.</p>
    <p v-click="3" class="rise" style="color: var(--muted); font-size: 27px">Un despliegue es eso: componentes asignados a nodos.</p>
  </div>
</div>

---

# Un despliegue completo

<UmlCanvas :w="1136" :h="440">
  <ArqBox kind="node" x="0" y="110" :w="260" :h="200" name="PC del usuario" />
  <ArqBox id="nav" kind="client" x="25" y="200" :w="210" :h="80" name="Navegador" />
  <ArqBox v-click="1" kind="node" x="380" y="40" :w="330" :h="360" name="Servidor de aplicación" />
  <ArqBox v-click="1" id="app" x="410" y="180" :w="270" :h="90" name="App de pedidos" />
  <ArqBox v-click="2" kind="node" x="840" y="20" :w="280" :h="190" name="Servidor de datos" />
  <ArqBox v-click="2" id="db" kind="db" x="900" y="80" :w="160" :h="110" name="Pedidos" />
  <ArqBox v-click="3" id="pag" kind="ext" x="860" y="300" :w="260" :h="84" name="EmepePagos" />
  <Rel v-click="1" from="nav" to="app" kind="navigable" label="HTTPS" :labelDy="-6" />
  <Rel v-click="2" from="app" to="db" kind="navigable" :fromAt="0.3" :toAt="0.6" label="TCP/IP" />
  <Rel v-click="3" from="app" to="pag" kind="navigable" :fromAt="0.75" label="HTTPS" :labelDy="28" />
</UmlCanvas>

<p v-click="3" class="small rise">Los sistemas externos se pueden dibujar sin su nodo: no los controlamos.</p>

---
layout: pregunta
transition: zoom-soft
---

<div class="kicker-mono">›// comparemos</div>

# La app y la base en el mismo nodo, o en dos. ¿Qué cambia?

<div v-click class="resp rise">En dos nodos, cada parte se puede <strong>escalar y reemplazar por separado</strong>, y una falla no se lleva puesta a la otra. A cambio, hay que pagar la <strong>red</strong> entre ellas.</div>

<!--
Dibujá en el pizarrón los dos despliegues antes de revelar.
Es la primera aparición del trade-off: lo vamos a ver en cada clase de arquitectura.
-->

---

# Diagrama de componentes

<div style="display: grid; grid-template-columns: 640px 1fr; gap: 40px; align-items: center">
  <svg viewBox="0 0 640 250" class="uml">
    <rect x="10" y="80" width="230" height="90" rx="8" fill="#fbe9eb" stroke="#7a1f2b" stroke-width="3.5" />
    <text x="110" y="132" text-anchor="middle" class="t-name">Pedidos</text>
    <rect x="400" y="80" width="230" height="90" rx="8" fill="#fbe9eb" stroke="#7a1f2b" stroke-width="3.5" />
    <text x="515" y="132" text-anchor="middle" class="t-name">Stock</text>
    <g v-click="1">
      <line x1="240" y1="125" x2="300" y2="125" stroke="#7a1f2b" stroke-width="3.5" />
      <path d="M318 103 A 22 22 0 0 0 318 147" fill="none" stroke="#7a1f2b" stroke-width="3.5" />
      <text x="250" y="70" class="t-lbl" style="font-style:italic">requiere</text>
    </g>
    <g v-click="2">
      <line x1="400" y1="125" x2="345" y2="125" stroke="#7a1f2b" stroke-width="3.5" />
      <circle cx="330" cy="125" r="15" fill="#fff" stroke="#7a1f2b" stroke-width="3.5" />
      <text x="350" y="200" class="t-lbl" style="font-style:italic">provee ConsultaStock</text>
    </g>
  </svg>
  <div style="font-size: 30px; line-height: 1.3">
    <p class="rise">Muestra módulos como <strong>cajas negras</strong> y las dependencias entre ellos.</p>
    <p v-click="1" class="rise"><strong>Semicírculo:</strong> la interfaz que el componente <strong>necesita</strong>.</p>
    <p v-click="2" class="rise"><strong>Círculo:</strong> la interfaz que el componente <strong>ofrece</strong>.</p>
  </div>
</div>

---

# Un diagrama, un nivel

<div style="display: grid; grid-template-columns: repeat(3, 1fr); gap: 30px; margin-top: 18px">
  <div v-click class="card rise"><span class="big">Dominio</span>Clases, objetos y secuencias entre objetos del modelo.</div>
  <div v-click class="card rise"><span class="big">Aplicación</span>Componentes y servicios, y los mensajes entre ellos.</div>
  <div v-click class="card azul rise"><span class="big">Infraestructura</span>Nodos, redes y dónde corre cada componente.</div>
</div>

<p v-click class="small rise" style="margin-top: 36px; color: var(--ink)">Cada diagrama elige <strong>un</strong> nivel. Mezclar, por ejemplo, objetos del dominio con nodos en el mismo dibujo es un error.</p>

---

<div class="dato-fila">
  <div class="dato-n">4</div>
  <div class="dato-t">diagramas para el primer cuatrimestre: <strong>clases, objetos, secuencia y despliegue</strong>.
    <small>Siempre, como mínimo, uno de clases y uno de secuencia. Los parcialitos teóricos se complementan con ellos: conviene estudiarlos desde ahora.</small>
  </div>
</div>

---
transition: zoom-soft
---

# Antes de entregar un diagrama

<ul style="font-size: 39px; line-height: 1.35">
  <li v-click class="rise"><strong>Nombres claros</strong> en clases, mensajes y componentes.</li>
  <li v-click class="rise"><strong>Parámetros completos</strong> en cada método.</li>
  <li v-click class="rise"><strong>Completar con el enunciado</strong> todo lo que diga.</li>
  <li v-click class="rise">Si algo no está claro, <strong>una nota explicativa</strong>.</li>
  <li v-click class="rise"><strong>Coherencia</strong> entre los diagramas y con la implementación.</li>
</ul>

---
layout: frase
transition: zoom-soft
---

# No hay una única solución correcta. Pero <span class="r">mezclar técnicas</span> y perder coherencia sí es incorrecto.

---

# Dónde diagramar

<ul style="font-size: 42px; line-height: 1.35">
  <li v-click class="rise"><strong>Draw.io:</strong> gratuito, desde el navegador.</li>
  <li v-click class="rise"><strong>Lucidchart:</strong> diagramas en línea.</li>
  <li v-click class="rise"><strong>Miro:</strong> pizarra colaborativa.</li>
</ul>

<p v-click class="small rise" style="margin-top: 26px; font-size: 30px; color: var(--ink)">También se puede escribir el diagrama como código, con <strong>Mermaid</strong>.</p>

---

# Mermaid: el diagrama como texto

<div style="display: grid; grid-template-columns: 0.85fr 1.15fr; gap: 30px; align-items: center">

```md
classDiagram
  direction LR
  Cliente "1" --> "*" Pedido
  Pedido *-- LineaDePedido
```

```mermaid {scale: 1.2}
classDiagram
  direction LR
  Cliente "1" --> "*" Pedido
  Pedido *-- LineaDePedido
```

</div>

<p class="small" style="margin-top: 18px">Se escribe texto y se obtiene el diagrama. Es más complejo de usar que un software de diagramado.</p>

---
transition: zoom-soft
---

# Referencias

<ul class="refs">
  <li>Booch, G., Rumbaugh, J. y Jacobson, I. <em>El lenguaje unificado de modelado</em> (2.ª ed.).</li>
  <li>Rumbaugh, J., Jacobson, I. y Booch, G. <em>El lenguaje unificado de modelado: manual de referencia</em> (2.ª ed.).</li>
  <li>Alhir, S. S. <em>Learning UML</em>. O'Reilly.</li>
  <li>Object Management Group. <em>About the Unified Modeling Language</em>.</li>
  <li>Wikipedia. <em>List of Unified Modeling Language tools</em>.</li>
  <li>Spolsky, J. <em>The law of leaky abstractions</em>.</li>
  <li>Fowler, M. <em>Patterns of enterprise application architecture</em>.</li>
</ul>

---
layout: center
transition: zoom-soft
---

# ¡Gracias!

<p class="mano" style="margin-top: 26px; transform: rotate(-2deg)">Lo que no cerró hoy, preguntalo hoy.</p>

<p class="small" style="margin-top: 34px">Apunte de la clase: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
