# Diseño por capas 2

## Objetivo

Incorporar la capa de servicios al diseño por capas, representar las operaciones de una aplicación web con diagramas de secuencia por capas y conocer otras formas de separar responsabilidades.

## Introducción

En el apunte de diseño por capas, el controlador obtenía los objetos, invocaba al dominio y guardaba el resultado. Sin embargo, el trabajo del controlador es traducir el pedido HTTP: coordinar una operación completa es otra responsabilidad. En este apunte se presenta la capa que asume esa responsabilidad, la capa de servicios, y se muestra cómo se representan las operaciones de lectura, de escritura y de acceso a sistemas externos. También se presentan otras dos formas de separar responsabilidades: la arquitectura hexagonal y la clean architecture.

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

## Resumen

La capa de servicios coordina las operaciones y utiliza los repositorios, mientras que las reglas de negocio permanecen en el dominio; trasladarlas al servicio produce un modelo anémico. En los diagramas de secuencia por capas, cada participante indica su capa y cada dato se obtiene antes de utilizarlo. La arquitectura hexagonal y la clean architecture persiguen el mismo objetivo: que el dominio no dependa de los detalles.

## Referencias

- Cockburn, A. (2005). *Hexagonal architecture*. alistair.cockburn.us.
- Fowler, M. (2002). *Patterns of enterprise application architecture*. Addison-Wesley.
- Fowler, M. (2003). *Anemic domain model*. martinfowler.com.
- Martin, R. C. (2017). *Clean architecture: a craftsman's guide to software structure and design*. Prentice Hall.
