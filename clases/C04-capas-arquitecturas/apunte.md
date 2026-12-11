# Diseño por capas 2 y arquitecturas de software

## Objetivo

Incorporar la capa de servicios al diseño por capas, representar las operaciones de una aplicación web con diagramas de secuencia por capas y comprender cómo evoluciona una arquitectura cuando un servidor no alcanza.

## Introducción

En el apunte de diseño por capas, el controlador obtenía los objetos, invocaba al dominio y guardaba el resultado. Sin embargo, el trabajo del controlador es traducir el pedido HTTP: coordinar una operación completa es otra responsabilidad. En la primera parte de este apunte se presenta la capa que asume esa responsabilidad, la capa de servicios, y se muestra cómo se representan las operaciones de lectura, de escritura y de acceso a sistemas externos. También se presentan otras dos formas de separar responsabilidades: la arquitectura hexagonal y la clean architecture.

En la segunda parte se presenta qué es una arquitectura de software y cómo evoluciona cuando un único servidor no alcanza: el monolito, el escalado vertical y horizontal, el balanceador de carga y la especialización de componentes.

Todos los ejemplos pertenecen al mismo dominio: ReservaCancha, una aplicación web para reservar canchas de pádel en un club.

## ¿Qué es la capa de servicios?

La **capa de servicios** se ubica entre los controladores y el dominio. Sus responsabilidades son:

- Orquestar las operaciones del dominio, es decir, combinar operaciones simples para completar una tarea.
- Utilizar los repositorios para obtener y guardar los objetos del dominio.

Es importante tener en cuenta que la capa de servicios no contiene reglas de negocio: esas siguen en el dominio. Es, en definitiva, una fachada sobre el dominio, que ofrece un punto de entrada simple a cada operación del sistema.

### El Data Mapper

El **Data Mapper** traduce entre los objetos del dominio y las estructuras de la base de datos. Gracias a él, el dominio es independiente de los datos: no conoce tablas ni columnas. En el curso, los repositorios cumplen ese papel y la capa de servicios los coordina.

### La arquitectura completa

En la Figura 1 se representa la arquitectura en capas de ReservaCancha. Comenzando desde arriba, el navegador envía los pedidos al controlador, que los traduce y los delega en el servicio. A continuación, el servicio coordina el trabajo: invoca al dominio y obtiene y guarda los objetos a través del repositorio, que es el único que accede a la base de datos. Por último, se observa que el repositorio crea los objetos del dominio a partir de los datos: es el único caso en el que una capa inferior utiliza a una superior.

![Figura 1. Arquitectura en capas de ReservaCancha.](figuras/capas.png)

| Pieza | Responsabilidad |
| --- | --- |
| Presentación | Atiende al usuario y envía las solicitudes a los controladores. |
| Controlador | Expone los *endpoints* y traduce los datos de entrada. |
| Servicio | Coordina la tarea: obtiene objetos de los repositorios e invoca al dominio las veces que sea necesario. |
| Dominio | Contiene las funcionalidades y las reglas del negocio. |
| Repositorio | Consulta, crea y elimina registros en la base de datos, y los traduce a objetos. |

*Tabla 1. Responsabilidades de cada pieza.*

### Modelo anémico

Un error frecuente consiste en trasladar las reglas de negocio al servicio, de modo que los objetos del dominio solo tienen *getters* y *setters*. Este error se conoce como **modelo anémico**, y reemplaza el paradigma de objetos por uno procedural:

```java
// ReservaService
for (Reserva r : delDia)
    if (r.getHora().equals(hora))
        throw new CanchaOcupada();
Reserva nueva = new Reserva();
nueva.setHora(hora);
```

En su lugar, el servicio coordina y la regla que impide superponer reservas vive en el dominio, en este caso en la Agenda de la cancha:

```java
// ReservaService
Agenda agenda = new Agenda(cancha, delDia);
Reserva nueva = agenda.reservar(jugador, hora);
reservas.save(nueva);
```

## Operaciones en una aplicación web

Las operaciones de una aplicación web se representan con diagramas de secuencia por capas. En ellos se aplican dos reglas:

- Sobre cada participante se indica la capa a la que pertenece.
- Ningún mensaje tiene parámetros vacíos, y ningún dato aparece sin que antes se lo haya obtenido de la capa que corresponde.

### Lectura

En la Figura 2 se representa la consulta de las reservas de un jugador. Comenzando desde la izquierda, el Jugador envía un pedido HTTP al controlador, que lo traduce en el mensaje `reservasDe(7)` al servicio. A continuación, el servicio obtiene las reservas del repositorio y las devuelve. Por último, el controlador responde con el código 200 y una lista de DTO.

![Figura 2. Secuencia por capas de una lectura.](figuras/lectura.png)

### Escritura

En la Figura 3 se representa la reserva de una cancha. Comenzando desde la izquierda, el controlador envía `reservar` al servicio con el jugador, la cancha y el horario. A continuación, el servicio obtiene del repositorio las reservas de esa cancha para ese día y crea la Agenda con ellas. Siguiendo hacia la derecha, el servicio le pide a la Agenda que registre la reserva, y la Agenda verifica que no haya superposición. Por último, el servicio guarda la reserva nueva a través del repositorio. Para simplificar, no se dibujan los repositorios de Jugador y de Cancha; si se los utiliza, se los debe dibujar.

![Figura 3. Secuencia por capas de una escritura.](figuras/escritura.png)

### Acceso a una fuente externa

En la Figura 4 se representa el cobro de la seña con EmepePagos, un sistema externo. La Reserva no conoce los detalles de la comunicación: utiliza una interfaz propia, que EmepePagosClient implementa traduciendo cada mensaje a un pedido HTTP. Se trata del patrón Adapter presentado en el apunte de patrones de diseño.

![Figura 4. Acceso a un sistema externo desde el dominio.](figuras/externa.png)

### El dato que nadie fue a buscar

En los diagramas de secuencia por capas es frecuente que un dato aparezca como parámetro de un mensaje sin que ningún participante lo haya obtenido antes. Por ejemplo, el servicio crea la Agenda con las reservas del día sin haberlas consultado al repositorio. Cada dato se debe obtener antes de utilizarlo, de la capa que corresponde, como se observa en la Figura 3.

## Otras formas de separar responsabilidades

### Arquitectura hexagonal

En la **arquitectura hexagonal**, el dominio está en el centro y no conoce nada de lo que está afuera.

- **Puertos:** interfaces que define el dominio para comunicarse con el exterior.
- **Adaptadores:** convierten cada tecnología, como HTTP, SQL o un servicio externo, en llamadas a esos puertos.

En la Figura 5, el controlador HTTP utiliza un puerto de entrada, y el repositorio SQL y el cliente de EmepePagos implementan puertos de salida. En las pruebas, un repositorio en memoria es otro adaptador del mismo puerto.

![Figura 5. Arquitectura hexagonal.](figuras/hexagonal.png)

### Clean architecture

La **clean architecture** organiza el sistema en círculos concéntricos, con las reglas más estables en el centro. Su principio es la **regla de dependencia**: las dependencias del código apuntan siempre hacia adentro. En la Figura 6 se representan los círculos: entidades, casos de uso, adaptadores, y *frameworks* y *drivers*.

![Figura 6. Clean architecture.](figuras/clean.png)

El diseño por capas, la arquitectura hexagonal y la clean architecture son perspectivas distintas de un mismo problema: que el dominio no dependa de los detalles.

## ¿Qué es una arquitectura de software?

La **arquitectura de software** es la estructura de un sistema: sus componentes, lo que cada uno expone hacia afuera y cómo se relacionan entre sí.

La arquitectura se elige a partir de los atributos de calidad. En la Tabla 2 se comparan tres sistemas: con requerimientos tan distintos, cada uno necesita otra arquitectura. A su vez, sistemas muy distintos con requerimientos parecidos pueden compartir la misma.

| Requerimiento | Sistema 1 | Sistema 2 | Sistema 3 |
| --- | --- | --- | --- |
| Transacciones | X | 10 X | 1000 X |
| Almacenamiento | MB | GB | TB |
| Dónde corre | Una placa de bajo costo | Un servidor | Un clúster |
| Tiempo de respuesta | 1 s | 100 ms | Depende del cliente |

*Tabla 2. Requerimientos de tres sistemas.*

### El monolito

En un **monolito**, toda la aplicación se desarrolla y se ejecuta como una sola unidad. En la Figura 7, los jugadores y la administración utilizan la misma aplicación, que corre en un único servidor junto con la base de datos.

![Figura 7. ReservaCancha como monolito.](figuras/monolito.png)

Esta arquitectura es la más simple, pero plantea varias preguntas: qué ocurre si falla la aplicación o la base de datos, cómo se despliega una versión nueva, qué ocurre si los pedidos se demoran y qué ocurre si una parte consume muchos recursos.

### Cliente liviano, desacoplado o pesado

- **Cliente liviano:** el servidor tiene casi toda la lógica y arma las vistas. Es mantenible y seguro, pero el servidor se convierte en el cuello de botella.
- **Cliente desacoplado:** igual que el liviano, pero la interfaz es un proyecto aparte que consume la API del servidor.
- **Cliente pesado:** la lógica se reparte entre cliente y servidor, y el cliente también presenta los datos.

Separar la interfaz del servidor permite desplegarlos y escalarlos por separado.

## ¿Qué ocurre cuando un servidor no alcanza?

### Punto único de falla

Si todo el sistema corre en un solo nodo y ese nodo cae, cae todo el sistema. Ese nodo es un **punto único de falla**. Por ejemplo, con una disponibilidad del 99,9 %, el sistema queda casi nueve horas sin servicio por año.

### Saturación

Un servidor atiende una cantidad limitada de pedidos por segundo. Por ejemplo, con cuatro procesos que tardan 0,8 s por pedido, atiende como máximo cinco pedidos por segundo. Cuando la utilización se acerca al 100 %, la latencia no crece de a poco: se dispara, y cuando la cola se llena, el servidor rechaza pedidos. El servidor no está roto: está saturado.

### Escalado vertical y horizontal

- **Escalado vertical:** consiste en reemplazar el servidor por uno más grande. Durante el cambio, el sistema queda fuera de servicio, la capacidad crece cada vez menos mientras el costo crece cada vez más, y existe un techo. A su vez, sigue habiendo un solo nodo.
- **Escalado horizontal:** consiste en agregar servidores iguales. Un **balanceador de carga** es la única entrada al sistema y reparte los pedidos entre ellos.

En la Figura 8 se representa el escalado horizontal.

![Figura 8. Escalado horizontal con un balanceador de carga.](figuras/horizontal.png)

| Criterio | Vertical | Horizontal |
| --- | --- | --- |
| Tolerancia a fallos | Sigue habiendo un solo nodo. | Si cae un nodo, atienden los otros. |
| Mantenibilidad | La arquitectura no cambia. | Se agregan piezas: el balanceador, los nodos iguales y el estado compartido. |
| Costo de escalar | Crece más rápido que la capacidad y tiene techo. | Se agrega de a un nodo, sin techo práctico. |

*Tabla 3. Escalado vertical y horizontal.*

Escalar verticalmente no es un error: es lo primero y lo más simple. El problema es depender solo de eso.

Existen dos formas de escalar horizontalmente:

- **Ruteo:** cada pedido se dirige a un nodo según un criterio, como el cliente, el tipo de usuario o la funcionalidad.
- **Replicación:** se ejecutan copias iguales de la misma aplicación detrás de un balanceador de carga.

En ambos casos, si el cuello de botella es la base de datos, el problema no se soluciona.

### El balanceador de carga

El balanceador elige a qué nodo enviar cada pedido según un algoritmo:

- **Round Robin:** reparte los pedidos por turnos.
- **Least Connections:** elige el nodo con menos conexiones activas. Funciona mejor cuando algunos pedidos tardan mucho más que otros.
- **Source:** elige el nodo según la dirección de origen, de modo que el mismo cliente llega siempre al mismo nodo.

Para que el balanceador no envíe pedidos a un nodo caído, realiza **health checks**: consulta periódicamente un *endpoint* de cada nodo y, si falla varias veces seguidas, lo saca de la rotación hasta que vuelva a responder.

### Dónde vive la sesión

Si cada servidor guarda la sesión del usuario en su memoria, el siguiente pedido puede llegar a otro nodo que no la conoce. Existen dos alternativas:

- **Sesiones fijas:** el balanceador envía siempre al mismo cliente al mismo nodo. Si ese nodo cae, se pierden sus sesiones.
- **Sesión compartida:** los servidores no guardan estado y la sesión vive en un almacenamiento compartido. Cualquier nodo atiende a cualquier usuario.

Por lo tanto, para escalar horizontalmente los servidores deben ser intercambiables, es decir, no deben guardar estado. El almacenamiento compartido pasa a ser una dependencia crítica.

### El balanceador también puede fallar

Con un único balanceador, aunque haya varios servidores sanos, si el balanceador cae no ingresa ningún pedido: se resolvió un punto único de falla y se creó otro. La solución consiste en utilizar dos balanceadores, uno activo y otro pasivo, que comparten una dirección IP virtual. Si el pasivo deja de recibir las señales del activo, toma la dirección: este mecanismo se denomina **failover**.

### El cuello de botella se mueve

Al escalar la aplicación, todos los nodos siguen utilizando la misma base de datos, que pasa a ser el nuevo cuello de botella. Una caché para las lecturas frecuentes reduce la carga sobre la base de datos, aunque agrega el problema de mantener los datos actualizados.

## Notación del curso: el LB-Cluster

Para simplificar los diagramas, en el curso se utiliza el **LB-Cluster**: un símbolo que representa N nodos con el mismo componente y un balanceador que reparte los pedidos entre ellos, como se observa en la Figura 9.

![Figura 9. Un balanceador con tres nodos y su representación como LB-Cluster.](figuras/cluster.png)

### Especializar

Además de replicar, se pueden separar los componentes según el tipo de usuario y dirigir el tráfico a cada uno. En la Figura 10, los jugadores utilizan un LB-Cluster propio y la administración, una aplicación aparte. Cada componente escala por su cuenta: un pico de reportes ya no afecta a los jugadores.

![Figura 10. Componentes especializados por tipo de usuario.](figuras/especializar.png)

### Resiliencia básica

El escalado no es infinito ni instantáneo, y los sistemas externos fallan. Por lo tanto, el diseño debe contemplar algunos mecanismos básicos:

- **Timeout:** no esperar indefinidamente a un sistema que no responde.
- **Reintento:** volver a intentar una operación que falló por una causa pasajera.
- **Límite de pedidos:** limitar cuántos pedidos se aceptan por segundo.
- **Failover:** pasar a una réplica cuando la principal cae.

Estos mecanismos se profundizan en el apunte de integración sincrónica.

## Resumen

La capa de servicios coordina las operaciones y utiliza los repositorios, mientras que las reglas de negocio permanecen en el dominio; trasladarlas al servicio produce un modelo anémico. En los diagramas de secuencia por capas, cada participante indica su capa y cada dato se obtiene antes de utilizarlo. La arquitectura hexagonal y la clean architecture persiguen el mismo objetivo: que el dominio no dependa de los detalles. Por otro lado, un sistema en un solo nodo tiene un punto único de falla y un techo. El escalado horizontal requiere un balanceador de carga y servidores sin estado, y desplaza el cuello de botella hacia la base de datos. En el curso, el LB-Cluster simplifica la representación de un conjunto de nodos balanceados.

## Referencias

- Cockburn, A. (2005). *Hexagonal architecture*. alistair.cockburn.us.
- Fowler, M. (2002). *Patterns of enterprise application architecture*. Addison-Wesley.
- Fowler, M. (2003). *Anemic domain model*. martinfowler.com.
- Martin, R. C. (2017). *Clean architecture: a craftsman's guide to software structure and design*. Prentice Hall.
- Prieto, G. (2026). *De un nodo a muchos: load balancing*. Presentación interactiva de la cátedra.
