# Diseño por capas y atributos de calidad

## Objetivo

Comprender cómo se organiza una aplicación en niveles y en capas, y utilizar los atributos de calidad para guiar y justificar las decisiones de diseño.

## Introducción

Casi cualquier aplicación tiene cuatro partes: una interfaz para quien la usa, reglas de negocio complejas y cambiantes, datos que se conservan durante años e integraciones con sistemas externos que ya resuelven algo. A su vez, debe atender muchos pedidos al mismo tiempo.

Para que cada una de esas partes se pueda entender y modificar por separado, se organiza la aplicación en niveles y en capas. En este apunte se presentan, en primer lugar, la arquitectura cliente-servidor y la de tres niveles. A continuación, se describen las capas de una aplicación y las piezas que componen cada una. Por último, se presentan los atributos de calidad, que orientan cada decisión de diseño.

## ¿Qué es la arquitectura cliente-servidor?

En la arquitectura **cliente-servidor**, un proceso, el cliente, accede a recursos o servicios que provee otro proceso, el servidor, a través de la red. El cliente envía un pedido y el servidor devuelve una respuesta.

Es importante tener en cuenta que la relación no se limita a un navegador y un servidor web. Cualquier parte que consume un servicio de otra es su cliente: por ejemplo, la aplicación es cliente de la base de datos.

## ¿Qué es la arquitectura de tres niveles?

La **arquitectura de tres niveles** separa la aplicación en tres partes que se pueden ejecutar en nodos distintos:

- **Nivel de presentación:** se ocupa de la interacción con el usuario, mediante pantallas o interfaces de programación.
- **Nivel de lógica:** contiene las reglas de negocio.
- **Nivel de datos:** contiene las estructuras y las bases de datos.

En la Figura 1 se representan los tres niveles. Comenzando desde la izquierda, el navegador se comunica por HTTPS con la aplicación, que a su vez accede por TCP/IP a la base de datos.

![Figura 1. Arquitectura de tres niveles.](figuras/niveles.png)

En una tienda en línea, por ejemplo, mostrar el carrito con su total es responsabilidad de la presentación; aplicar un descuento por compra mayorista o verificar el stock antes de cobrar es responsabilidad de la lógica; y guardar el pedido confirmado es responsabilidad de los datos.

## ¿Qué es el diseño por capas?

Dentro de la aplicación, el **diseño por capas** reparte las responsabilidades en tres capas: presentación, dominio y datos. Se aplican tres reglas:

- Cada capa tiene una responsabilidad y no resuelve la de otra.
- Una capa utiliza a la capa inmediatamente inferior, sin saltearla y sin depender de las capas superiores.
- Algunos aspectos, como la seguridad, la concurrencia o la sesión, atraviesan todas las capas y se denominan transversales.

### Elementos principales

En la Figura 2 se representan las capas y las piezas que componen cada una.

![Figura 2. Capas de una aplicación y sus piezas.](figuras/capas.png)

- **Controlador:** es el intermediario entre la presentación y el dominio. Recibe el pedido HTTP, traduce los datos recibidos a objetos del dominio y arma la respuesta.
- **Modelo de dominio:** contiene los objetos del negocio y sus reglas.
- **Repositorio:** esconde los detalles de la base de datos detrás de operaciones como `findById`, `save` y `delete`.
- **Cliente o Proxy:** contiene la lógica de comunicación con un sistema externo.
- **DTO:** objeto simple, sin comportamiento, que transporta datos entre capas.

### El controlador traduce

El controlador no es un simple pasamanos. Recibe un DTO, obtiene los objetos del dominio, le pide al dominio que realice el trabajo y devuelve otro DTO:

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

En el apunte de arquitecturas se presenta la capa de servicios, que libera al controlador de la coordinación de repositorios.

### Formas de organizar el dominio

- **Transaction Script:** un procedimiento por operación, con toda su lógica.
- **Table Module:** una clase por tabla, con las funciones que operan sobre ella.
- **Domain Model:** objetos que tienen datos y comportamiento.

En el curso y en el trabajo práctico se utiliza Domain Model. Por lo tanto, cada regla vive en el objeto que tiene la información para resolverla. En el ejemplo siguiente, la regla para agregar un producto al carrito está en Carrito, y no en el controlador ni en la base de datos:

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

### Formas de persistir

- **Active Record:** el propio objeto sabe guardarse y buscarse.
- **Data Mapper:** clases separadas, los repositorios, se encargan de guardar y buscar los objetos.

En la Figura 3 se comparan ambas formas. A la izquierda, Pedido tiene los métodos `save` y `find`. A la derecha, esos métodos están en PedidoRepository, y Pedido no sabe que existe una base de datos. En el curso y en el trabajo práctico se utiliza Data Mapper.

![Figura 3. Active Record y Data Mapper.](figuras/persistencia.png)

### Ejemplo

En la Figura 4 se representa una aplicación web completa. Comenzando desde arriba, el navegador envía un pedido HTTP al CarritoController. Siguiendo hacia abajo, el controlador obtiene el Carrito, que se compone de ítems y cada ítem conoce su Producto. Por último, el controlador guarda el carrito a través de CarritoRepository, que es el único que accede a la base de datos.

![Figura 4. Las capas de una aplicación web.](figuras/web.png)

### Errores frecuentes

El error más frecuente consiste en que el dominio pida datos al usuario o escriba en pantalla:

```java
public void confirmar() {
    Scanner in = new Scanner(System.in);
    String cupon = in.nextLine();
    // ...
    System.out.println("Total: " + total);
}
```

En su lugar, los datos deben entrar como parámetros y el resultado se debe devolver. Mostrarlo es trabajo de la presentación:

```java
public Decimal confirmar(Cupon cupon) {
    // ...
    return total;
}
```

Otras señales de capas mezcladas son:

- Validar el formato de un dato de entrada, como un email o un número, dentro del dominio.
- Crear una clase por actor con todas sus acciones, como `Cliente.comprar()` o `Cliente.verCarrito()`.
- Guardar todo en memoria, en listas estáticas, en lugar de utilizar repositorios.
- Incluir pantallas o actores con sus acciones en el diagrama de clases del dominio. Ese diagrama debe contener solo los objetos del negocio y sus reglas.

En el curso, la seguridad se considera un dominio aparte y no se mezcla con las reglas del negocio.

## ¿Qué son los atributos de calidad?

Los **atributos de calidad** indican cómo debe comportarse un sistema, no qué debe hacer. Son requerimientos que van más allá de los funcionales y orientan cada decisión de diseño.

En la Tabla 1 se resumen los atributos que se utilizan en el curso. Los seis primeros provienen de la norma ISO/IEC 9126, hoy reemplazada por la ISO/IEC 25010. La escalabilidad no figura en esa norma, pero es central para esta materia.

| Atributo | Definición | Subcaracterísticas |
| --- | --- | --- |
| Confiabilidad | Funcionar de forma consistente y predecible, sin fallar, durante un tiempo y bajo ciertas condiciones. | Madurez, disponibilidad, tolerancia a fallos, recuperabilidad. |
| Usabilidad | Ser aprendido, entendido y usado bajo ciertas condiciones. | Aprendizaje, operabilidad, atractivo, cumplimiento de convenciones. |
| Mantenibilidad | Ser modificado, corregido, adaptado o mejorado durante la vida útil. | Análisis, cambio, estabilidad, verificación. |
| Portabilidad | Ser transferido de un ambiente a otro. | Adaptabilidad, instalación, coexistencia, reemplazo. |
| Funcionalidad | Proveer funciones que satisfagan las necesidades declaradas e implícitas. | Seguridad, adecuación, exactitud, interoperabilidad. |
| Eficiencia | Dar un rendimiento adecuado en relación con los recursos que utiliza. | Uso del tiempo, uso de recursos. |
| Escalabilidad | Soportar una carga mayor a la proyectada, o rendir más, si se le agregan recursos. | Capacidad de crecer en carga y en recursos. |

*Tabla 1. Atributos de calidad.*

### Cómo se mejora cada atributo

- **Confiabilidad:** se mejora con redundancia, es decir, con réplicas de los componentes críticos, y evitando puntos únicos de falla. Se paga en costo y en complejidad.
- **Usabilidad:** la operabilidad depende del diseño, ya que influyen los tiempos de respuesta, la cantidad de pasos de una tarea y la disponibilidad. Se mide con estudios con usuarios reales.
- **Mantenibilidad:** se mejora con responsabilidades claras, como las que establecen las capas, con buena documentación y con el modelo adecuado. Es el atributo que más trabajan los patrones de diseño.
- **Portabilidad:** se mejora documentando las dependencias, llevando la configuración a archivos y utilizando contenedores.
- **Funcionalidad:** la interoperabilidad depende de diseñar bien las interfaces de entrada y salida y de utilizar formatos estándar.
- **Escalabilidad:** si un sistema no escala, su rendimiento cae a niveles inaceptables, se rechazan pedidos o se pierde información. Se puede agregar hardware, que es costoso, utilizar estructuras de datos más livianas u otras bibliotecas, o cambiar la arquitectura. Este último camino se estudia en el apunte de arquitecturas.

### Escenarios

Un atributo de calidad solo se puede verificar si se escribe como un **escenario**, que se compone de una descripción, un estímulo y la respuesta esperada. En la Tabla 2 se presentan dos ejemplos de eficiencia.

| Elemento | Liquidación de sueldos | Venta de entradas |
| --- | --- | --- |
| Descripción | Corre una vez por mes, en el ambiente de prueba. | En producción atiende X usuarios a la vez, con respuestas de 300 ms. |
| Estímulo | Se inicia con N empleados y M registros por empleado. | Se abre la venta de un evento masivo y llegan diez veces más pedidos. |
| Respuesta | Termina en menos de X horas y utiliza menos del Y % de la memoria. | Los primeros X/2 usuarios operan con 1 s de latencia y el resto recibe un mensaje para reintentar más tarde. |

*Tabla 2. Escenarios de eficiencia.*

Por ejemplo, el requerimiento "el sistema tiene que ser rápido" no se puede verificar. Para que se pueda, debe indicar qué operación, con qué carga y cuánto se considera rápido: "con 200 usuarios simultáneos, la búsqueda de un producto responde en menos de 500 ms el 95 % de las veces".

### Compromisos

No es posible maximizar todos los atributos a la vez: mejorar uno suele empeorar otro. A su vez, no se exige lo mismo en todas las partes de un sistema: agregar un producto al carrito debe ser instantáneo, mientras que un reporte que se ejecuta de noche puede tardar.

Por lo tanto, la prioridad depende del sistema. En un home banking priman la seguridad y la confiabilidad; en una red social durante un evento mundial, la escalabilidad y la disponibilidad; y en una liquidación mensual de sueldos, la exactitud y la eficiencia del proceso. No existe una única respuesta correcta: lo importante es justificar la prioridad elegida.

## Resumen

La arquitectura de tres niveles separa presentación, lógica y datos. Dentro de la aplicación, las capas reparten las responsabilidades: los controladores traducen entre la presentación y el dominio, el modelo de dominio contiene los objetos con sus reglas, y los repositorios y clientes esconden la base de datos y los sistemas externos. En el curso se utilizan Domain Model y Data Mapper. Los atributos de calidad indican cómo debe comportarse el sistema, se escriben como escenarios verificables y siempre implican un compromiso entre ellos.

## Referencias

- Fowler, M. (2002). *Patterns of enterprise application architecture*. Addison-Wesley.
- Fowler, M. (2015). *Presentation domain data layering*. martinfowler.com.
- ISO/IEC 9126-1. (2001). *Software engineering: product quality. Part 1: quality model*.
- ISO/IEC 25010. (2011). *Systems and software quality requirements and evaluation (SQuaRE): system and software quality models*.
