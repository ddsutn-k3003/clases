# Arquitecturas de software

## Objetivo

Comprender qué es una arquitectura de software y cómo evoluciona cuando un único servidor no alcanza: el monolito, el escalado vertical y horizontal, el balanceador de carga y la especialización de componentes.

## Introducción

Los atributos de calidad orientan el diseño de cada aplicación, pero también deciden cómo se organizan sus componentes y en qué infraestructura corren. En este apunte se presenta qué es una arquitectura de software y cómo evoluciona cuando un único servidor no alcanza: el monolito, el escalado vertical y horizontal, el balanceador de carga y la especialización de componentes.

Todos los ejemplos pertenecen al mismo dominio: ReservaCancha, una aplicación web para reservar canchas de pádel en un club.

## ¿Qué es una arquitectura de software?

La **arquitectura de software** es la estructura de un sistema: sus componentes, lo que cada uno expone hacia afuera y cómo se relacionan entre sí.

La arquitectura se elige a partir de los atributos de calidad. En la Tabla 1 se comparan tres sistemas: con requerimientos tan distintos, cada uno necesita otra arquitectura. A su vez, sistemas muy distintos con requerimientos parecidos pueden compartir la misma.

| Requerimiento | Sistema 1 | Sistema 2 | Sistema 3 |
| --- | --- | --- | --- |
| Transacciones | X | 10 X | 1000 X |
| Almacenamiento | MB | GB | TB |
| Dónde corre | Una placa de bajo costo | Un servidor | Un clúster |
| Tiempo de respuesta | 1 s | 100 ms | Depende del cliente |

*Tabla 1. Requerimientos de tres sistemas.*

### El monolito

En un **monolito**, toda la aplicación se desarrolla y se ejecuta como una sola unidad. En la Figura 1, los jugadores y la administración utilizan la misma aplicación, que corre en un único servidor junto con la base de datos.

![Figura 1. ReservaCancha como monolito.](figuras/monolito.png)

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

En la Figura 2 se representa el escalado horizontal.

![Figura 2. Escalado horizontal con un balanceador de carga.](figuras/horizontal.png)

| Criterio | Vertical | Horizontal |
| --- | --- | --- |
| Tolerancia a fallos | Sigue habiendo un solo nodo. | Si cae un nodo, atienden los otros. |
| Mantenibilidad | La arquitectura no cambia. | Se agregan piezas: el balanceador, los nodos iguales y el estado compartido. |
| Costo de escalar | Crece más rápido que la capacidad y tiene techo. | Se agrega de a un nodo, sin techo práctico. |

*Tabla 2. Escalado vertical y horizontal.*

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

Para simplificar los diagramas, en el curso se utiliza el **LB-Cluster**: un símbolo que representa N nodos con el mismo componente y un balanceador que reparte los pedidos entre ellos. Se dibuja como un nodo con la anotación «LB-Cluster» arriba y el componente adentro, como se observa en la Figura 3.

![Figura 3. Un balanceador con tres nodos y su representación como LB-Cluster.](figuras/cluster.png)

### Especializar

Además de replicar, se pueden separar los componentes según el tipo de usuario y dirigir el tráfico a cada uno. En la Figura 4, los jugadores utilizan un LB-Cluster propio y la administración, una aplicación aparte. Cada componente escala por su cuenta: un pico de reportes ya no afecta a los jugadores.

![Figura 4. Componentes especializados por tipo de usuario.](figuras/especializar.png)

### Resiliencia básica

El escalado no es infinito ni instantáneo, y los sistemas externos fallan. Por lo tanto, el diseño debe contemplar algunos mecanismos básicos:

- **Timeout:** no esperar indefinidamente a un sistema que no responde.
- **Reintento:** volver a intentar una operación que falló por una causa pasajera.
- **Límite de pedidos:** limitar cuántos pedidos se aceptan por segundo.
- **Failover:** pasar a una réplica cuando la principal cae.

Estos mecanismos se profundizan en el apunte de integración sincrónica.

## Resumen

La arquitectura de un sistema se elige a partir de sus atributos de calidad. Un sistema en un solo nodo tiene un punto único de falla y un techo. El escalado horizontal requiere un balanceador de carga y servidores sin estado, y desplaza el cuello de botella hacia la base de datos. En el curso, el LB-Cluster simplifica la representación de un conjunto de nodos balanceados, y los componentes se pueden especializar por tipo de usuario o de operación.

## Referencias

- IBM. *What is monolithic architecture?*
- Cloudflare. *What is load balancing?*
- Prieto, G. (2026). *De un nodo a muchos: load balancing*. Presentación interactiva de la cátedra.
