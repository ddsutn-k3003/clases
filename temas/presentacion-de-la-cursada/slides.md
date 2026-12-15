---
theme: none
colorSchema: light
routerMode: hash
addons:
  - slidev-addon-ddsi
title: Presentación de la cursada
info: |
  Diseño de Sistemas de Información - K3003 - UTN FRBA
  Clase 1: Quiénes somos, cómo se trabaja y cómo se aprueba.
canvasWidth: 1280
aspectRatio: 16/9
transition: fade
layout: cover
---

::croquis::
<div class="croq" style="right:40px; top:24px; width:330px"><svg viewBox="0 0 320 190"><text x="6" y="28" class="t">cursada</text><path pathLength="1" d="M6 36 q20 6 40 0 t40 0"/><rect pathLength="1" x="20" y="52" width="280" height="130" rx="6"/><path pathLength="1" d="M20 84 h280 M76 84 v98 M132 84 v98 M188 84 v98 M244 84 v98 M20 128 h280"/><path pathLength="1" class="hatch" d="M132 128 l56 54 M150 128 l38 36 M132 146 l36 36"/><text x="30" y="76" class="s">sáb</text><text x="210" y="76" class="s">2027</text></svg></div>
<div class="croq" style="right:60px; bottom:40px; width:330px; animation-delay: -2s"><svg viewBox="0 0 330 150"><path pathLength="1" d="M10 100 q60 -70 110 -10 t110 -10 t90 -30"/><ellipse pathLength="1" cx="10" cy="100" rx="7" ry="7"/><ellipse pathLength="1" cx="120" cy="90" rx="7" ry="7"/><ellipse pathLength="1" cx="230" cy="80" rx="7" ry="7"/><ellipse pathLength="1" cx="318" cy="50" rx="7" ry="7"/><text x="0" y="140" class="s">construir</text><text x="200" y="128" class="s">evolucionar</text></svg></div>

::default::
<div class="sig rv1">&gt; ddsi --presentacion-de-la-cursada<span class="cur"></span></div>

# Presentación de la <span class="r">cursada</span>

<div class="sub rv3">Quiénes somos, cómo se trabaja y cómo se aprueba</div>

---

# Hoy

<div class="hoy">
  <div v-click class="rise"><div class="h-n">01</div><div class="h-t">Nosotros</div><div class="h-q">¿Quiénes somos y dónde está cada cosa?</div></div>
  <div v-click class="rise"><div class="h-n">02</div><div class="h-t">Evaluación</div><div class="h-q">¿Qué se rinde y cuándo?</div></div>
  <div v-click class="rise"><div class="h-n">03</div><div class="h-t">Aprobación</div><div class="h-q">¿Cómo se promociona y cómo se aprueba el TPA?</div></div>
</div>

<p v-click class="mano rise" style="margin-top: 78px">Si algo no cierra, frená la clase y preguntá.</p>

<!--
Decilo en serio desde el primer día: las dudas se resuelven en el momento, no después del parcial.
-->

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 160"><ellipse pathLength="1" cx="60" cy="50" rx="24" ry="24"/><path pathLength="1" d="M20 140 q40 -60 80 0"/><ellipse pathLength="1" cx="150" cy="44" rx="24" ry="24"/><path pathLength="1" d="M110 134 q40 -60 80 0"/><ellipse pathLength="1" cx="240" cy="50" rx="24" ry="24"/><path pathLength="1" d="M200 140 q40 -60 80 0"/></svg></div>

::default::
<div class="num-big">01</div>
<div class="kicker-mono">›// nosotros</div>

# Cómo vamos a <span class="r">trabajar</span>

<p class="q">Quiénes somos y dónde está cada cosa.</p>

---

# El equipo

<div class="cards c2">
  <div v-click class="card rise"><span class="big">Docente</span>Ing. Ezequiel J. Sosa</div>
  <div v-click class="card rise"><span class="big">Ayudantes</span>Ing. Ignacio Reyes<br>Santino L. Carrizo</div>
</div>

<p v-click class="small rise" style="margin-top: 34px">Sábados de 8:20 a 12:30, presencial. Algunas clases son virtuales: el cronograma lo indica.</p>

---
layout: pregunta
---

<div class="kicker-mono">›// ahora ustedes</div>

# Cuéntennos de ustedes

<ul style="line-height: 1.3; margin-top: 10px">
  <li v-click class="rise">¿Trabajan? ¿De qué?</li>
  <li v-click class="rise">¿Es la primera vez que cursan Diseño?</li>
  <li v-click class="rise">¿Están cursando Sistemas Operativos o Gestión de Datos?</li>
  <li v-click class="rise">¿Qué esperan de la materia?</li>
</ul>

<!--
Antes de la clase se mandó la encuesta de inicio: si ya hay resultados, mostralos acá.
Usá las respuestas para ajustar el repaso de Patrones de diseño 1 (herencia, interfaces, polimorfismo).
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
---

# En esta cursada los cuatrimestres están <span class="r">invertidos</span> respecto de otras.

<p class="bajada">Quien se cambie de curso a mitad de año tiene que ponerse al día con los temas del curso nuevo.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 160"><rect pathLength="1" x="10" y="10" width="170" height="140" rx="6"/><path pathLength="1" d="M30 46 h120 M30 76 h100 M30 106 h80"/><path pathLength="1" d="M206 96 l22 22 l52 -70"/><text x="190" y="40" class="t">60 %</text></svg></div>

::default::
<div class="num-big">02</div>
<div class="kicker-mono">›// evaluación</div>

# Cómo se <span class="r">evalúa</span>

<p class="q">Teoría, práctica y un trabajo práctico anual.</p>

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
  <ul>
    <li v-click class="rise">Al inicio de algunas clases, en el aula virtual.</li>
    <li v-click class="rise"><strong>10 preguntas</strong> en <strong>20 minutos</strong>.</li>
    <li v-click class="rise">Se aprueban con <strong>5,5</strong>.</li>
    <li v-click class="rise">Para practicar, hay cuestionarios del tema.</li>
  </ul>
  <div v-click class="resp rise"><strong>Ojo:</strong> no se puede volver a una pregunta anterior y los parcialitos <strong>no se recuperan</strong>. Si no se aprueba la cantidad mínima, se rinde toda la teoría en el parcial.</div>
</div>

---

# Práctica: los pre-parciales

<div class="dos" style="margin-top: 20px">
  <ul>
    <li v-click class="rise">Casos prácticos de un tema, en <strong>2 horas</strong>.</li>
    <li v-click class="rise">Se aprueban con el <strong>60 %</strong> de los puntos.</li>
    <li v-click class="rise">Un pre-parcial aprobado <strong>no se vuelve a rendir</strong> en el parcial.</li>
  </ul>
  <div v-click class="resp rise">Son una oportunidad <strong>extra</strong>: no consumen instancias de evaluación. Lo que no se aprobó antes, se rinde el día del parcial, tema por tema.</div>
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
---

# En el TPA se usa IA. En los parciales, <span class="r">no</span>.

<p class="bajada">Por eso la materia se enfoca en el diseño: es lo que hay que saber hacer en papel.</p>

---
layout: divisor
transition: curtain
---

::croquis::
<div class="croq" style="right:70px; top:40px; width:300px"><svg viewBox="0 0 300 160"><path pathLength="1" d="M30 10 h80 v120 l-40 -26 l-40 26 Z"/><text x="46" y="64" class="t">TPA</text><rect pathLength="1" x="150" y="30" width="140" height="110" rx="6"/><path pathLength="1" d="M168 62 h100 M168 90 h80 M168 118 h90"/></svg></div>

::default::
<div class="num-big">03</div>
<div class="kicker-mono">›// aprobación</div>

# Cómo se <span class="r">aprueba</span>

<p class="q">El TPA, la promoción y el final.</p>

---

# Cómo se aprueba el TPA

<ul style="line-height: 1.3; margin-top: 10px">
  <li v-click class="rise">Cada entrega se aprueba por separado y <strong>no se recupera</strong>.</li>
  <li v-click class="rise">Una entrega es el <strong>código en el repositorio</strong> antes de la fecha límite y su <strong>documentación</strong>.</li>
  <li v-click class="rise">Se desaprueba si falta la documentación, si no funciona el despliegue o los tests pedidos, o si no se participó de la entrega.</li>
</ul>

---

# Promoción y final

<div class="dos" style="margin-top: 10px">
  <div v-click class="rise">
    <h2>Promoción</h2>
    <ul>
      <li>Teoría de ambos parciales aprobada.</li>
      <li>Al menos un pre-parcial aprobado por parcial.</li>
      <li>Práctica con <strong>8 y 7</strong> (o 7 y 8) como mínimo.</li>
      <li>Al menos una entrega individual y una grupal del TPA aprobadas.</li>
    </ul>
  </div>
  <div v-click class="rise">
    <h2>Final</h2>
    <ul>
      <li>Teoría de ambos parciales aprobada.</li>
      <li>Práctica con 6 o 7.</li>
      <li>TPA aprobado.</li>
    </ul>
  </div>
</div>

<p v-click class="small rise" style="margin-top: 18px"><strong>No hay coloquio.</strong> El régimen completo está en el programa de la materia, en el aula virtual.</p>

---

# Cómo está ordenado el curso

<div class="hilo">
  <div v-click class="rise"><div class="h-n">marzo · abril</div><div class="h-t">Qué construimos</div><div class="h-q">UML, patrones del TPA, capas, atributos de calidad, monolito y observabilidad.</div></div>
  <div v-click class="rise"><div class="h-n">mayo · julio</div><div class="h-t">Cómo se conecta</div><div class="h-q">Aplicaciones web, integración sincrónica, persistencia, microservicios y cloud.</div></div>
  <div v-click class="rise"><div class="h-n">agosto · septiembre</div><div class="h-t">Cómo evoluciona la arquitectura</div><div class="h-q">Integración asincrónica, NoSQL, seguridad e IA.</div></div>
  <div v-click class="rise"><div class="h-n">septiembre · noviembre</div><div class="h-t">Cómo evoluciona el dominio</div><div class="h-q">Principios y patrones de diseño, modelado de dominio.</div></div>
</div>

<!--
Es el hilo de toda la materia: primero se construye una aplicación, después se la conecta con otras, después se hace crecer la arquitectura y por último se refina el dominio.
-->

---

# Para <span class="r">llevarse</span>

<ul>
  <li v-click class="rise">Todas las comunicaciones pasan por <strong>Discord</strong>; el contenido está en la <strong>página del curso</strong>.</li>
  <li v-click class="rise">Cada parcial tiene <strong>teoría</strong> (parcialitos) y <strong>práctica</strong> (pre-parciales).</li>
  <li v-click class="rise">El TPA tiene <strong>6 entregas</strong>: las primeras individuales y después en grupo.</li>
  <li v-click class="rise">En el TPA se usa IA; en los parciales, <strong>no</strong>: lo que se evalúa es el diseño.</li>
</ul>

---
layout: center
transition: zoom
---

# ¡<span class="r">Gracias</span>!

<p class="mano" style="margin: 14px 0 36px">Bienvenidos. Lo que no cerró hoy, preguntalo hoy.</p>

<p class="small">Apunte: <a href="apunte.pdf" target="_blank">apunte.pdf</a></p>
