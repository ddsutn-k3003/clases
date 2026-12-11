# Conceptos básicos y UML

## Objetivo

Presentar los factores que condicionan el diseño de un sistema y utilizar los cuatro diagramas UML que se emplean en el primer cuatrimestre del curso: el diagrama de clases, el de objetos, el de secuencia y el de despliegue.

## Introducción

Diseñar un sistema implica pensar en sus partes, en cómo se relacionan y en cómo colaboran para resolver un problema. Ese diseño no ocurre en el vacío: el software corre sobre recursos limitados, comparte esos recursos con otros procesos y se comunica con otras aplicaciones a través de una red. Por lo tanto, antes de dibujar el primer diagrama conviene conocer qué condiciona a un diseño.

Por otro lado, para comunicar el diseño a otras personas, y también para ordenar las propias ideas, se necesita un lenguaje común. Ese es el papel de UML.

En este apunte se presentan, en primer lugar, los conceptos básicos que condicionan un diseño y, a continuación, los conceptos generales de UML y los cuatro diagramas que se utilizan en el curso. Todos los ejemplos pertenecen al mismo dominio: un pedido en una tienda.

## ¿Qué condiciona un diseño?

Todo software necesita recursos para funcionar, y esos recursos son finitos. Muchas de las decisiones de diseño que se toman a lo largo del curso son, en el fondo, decisiones sobre cómo usar mejor estos recursos.

### Recursos

- **CPU:** se consume en tareas de cálculo intensivo, como encriptar, comprimir o procesar imágenes.
- **Memoria:** determina cuánta información se puede tener cargada a la vez.
- **Entrada y salida:** comprende el acceso a disco y a otros periféricos. Suele ser la parte más lenta de una operación.
- **Red:** permite la comunicación entre procesos y con otros sistemas.

Es importante tener en cuenta que muchos procesos compiten por los mismos recursos. El sistema operativo planifica su uso, y como consecuencia aparecen esperas y bloqueos que el diseño no puede ignorar.

### La memoria nunca alcanza

Las aplicaciones que se estudian en esta materia manejan muchos datos, reglas de negocio complejas y muchos pedidos simultáneos. Los datos viven en una base de datos y en memoria se carga solo lo necesario para cada operación. Por lo tanto, el conjunto de objetos que se dibuja en un diagrama de clases nunca está completo en memoria al mismo tiempo.

Antes de diseñar, conviene responder algunas preguntas:

- ¿La demanda es constante o tiene picos en ciertos días u horas?
- ¿La aplicación necesita más procesamiento, más memoria o ambas cosas?
- ¿El tiempo de respuesta es crítico o puede demorarse?

Las respuestas cambian el diseño. Este tema se retoma en el apunte de atributos de calidad.

### Abstracciones con fugas

Una abstracción esconde detalles para que se pueda trabajar sin pensar en ellos: una base de datos esconde cómo se guardan los datos en disco, una red esconde cómo viajan los paquetes y un *framework* esconde gran parte de la comunicación con el exterior. Sin embargo, toda abstracción no trivial deja ver, en algún grado, lo que esconde. Cuando la base de datos se vuelve lenta, la red se corta o el *framework* falla, los detalles ocultos reaparecen y el diseño los tiene que contemplar.

### Concurrencia

La **concurrencia** se produce cuando varias operaciones se ejecutan al mismo tiempo sobre los mismos datos. Cada operación, por separado, puede ser correcta y, sin embargo, el resultado de intercalarlas puede ser incorrecto.

En la Figura 1 se representa este problema. Comenzando desde la izquierda, Ana consulta el stock de un producto y obtiene una unidad. A continuación, Bruno realiza la misma consulta y obtiene el mismo resultado. Por último, ambos descuentan una unidad: el sistema vendió dos veces el mismo producto. Las transacciones, que resuelven este problema, se estudian en el apunte de persistencia relacional.

![Figura 1. Dos compras concurrentes de la última unidad de un producto.](figuras/concurrencia.png)

### Comunicación entre aplicaciones

Un sistema se compone de varias aplicaciones que se comunican a través de la red. La comunicación más frecuente en el curso es **HTTP**: un cliente envía un pedido y el servidor devuelve una respuesta.

```
POST /pedidos HTTP/1.1
Content-Type: application/json

{ "producto": 42, "cantidad": 1 }
```

```
HTTP/1.1 201 Created
Content-Type: application/json

{ "id": 1077 }
```

Elementos principales:

- **Método y ruta:** indican qué se pide y sobre qué recurso. En el ejemplo, se crea un pedido.
- **Código de estado:** indica cómo terminó el pedido. Los códigos 2xx indican éxito, los 4xx un error del cliente y los 5xx un error del servidor.
- **Cuerpo:** lleva los datos, habitualmente en formato JSON.

Dentro de la red propia, por ejemplo entre una aplicación y su base de datos, se suele utilizar TCP/IP directamente. Hacia afuera, como entre un navegador y la aplicación o entre la aplicación y un sistema externo, se utiliza HTTP sobre TLS, es decir, HTTPS. HTTP se estudia en detalle en el apunte de integración sincrónica.

## ¿Qué es UML?

**UML** es un lenguaje común para visualizar, especificar, construir y documentar las distintas partes de un sistema. Proporciona el vocabulario y las reglas para comunicar un diseño. Coloquialmente se lo asocia con "los diagramas", aunque el lenguaje es más amplio que ellos.

Es importante tener en cuenta que:

- Cada diagrama ofrece una vista distinta del mismo sistema. No es posible representar todo el sistema con un único diagrama.
- Todos los diagramas tienen un nombre que los identifica, y se deben generar tantos como sean necesarios.
- Los diagramas deben ser consistentes entre sí y con la implementación.

La especificación vigente (UML 2.5.1) define catorce tipos de diagramas, agrupados en dos familias.

- **Diagramas estructurales:** describen los elementos del sistema y las relaciones entre ellos. Se los llama estáticos porque no describen el comportamiento a lo largo del tiempo. Son los diagramas de clases, de objetos, de componentes, de despliegue y de paquetes, entre otros.
- **Diagramas de comportamiento:** describen cómo se comporta el sistema y cómo interactúan sus elementos a lo largo del tiempo. Se los llama dinámicos. Son los diagramas de secuencia, de comunicación, de actividad y de casos de uso, entre otros.

En el primer cuatrimestre se utilizan cuatro: el diagrama de clases, el de objetos y el de despliegue, que son estructurales, y el diagrama de secuencia, que es de comportamiento. El diagrama de componentes se presenta brevemente porque complementa al de despliegue.

## ¿Qué es un diagrama de clases?

El **diagrama de clases** permite visualizar la estructura de las clases que componen el sistema: sus atributos, sus métodos y las relaciones entre ellas.

### Elementos principales

Cada clase se representa con un rectángulo dividido en tres compartimentos, como se observa en la Figura 2.

![Figura 2. Anatomía de una clase.](figuras/anatomia.png)

Comenzando desde arriba, los compartimentos son:

1. **Nombre:** identifica a la clase.
2. **Atributos:** representan lo que la clase sabe. Se escriben como `visibilidad nombre: Tipo`.
3. **Métodos:** representan lo que la clase hace. Se escriben como `visibilidad nombre(parámetros): Tipo de retorno`.

La **visibilidad** indica desde dónde se puede acceder a un miembro: `+` pública, `-` privada y `#` protegida.

Algunos elementos agregan información a la clase:

- **Interfaz:** se indica con el estereotipo «interface» sobre el nombre. Define qué se puede hacer, sin decir cómo.
- **Clase abstracta:** se escribe el nombre en cursiva. No se puede instanciar.
- **Miembro estático:** se subraya. Pertenece a la clase y no a cada una de sus instancias.

### Relaciones entre clases

Las relaciones indican cómo se vinculan las clases entre sí. En la Tabla 1 se resumen las que se utilizan en el curso.

| Relación | Notación | Significado |
| --- | --- | --- |
| Asociación | Línea continua | Un objeto conoce a otro y puede enviarle mensajes. |
| Agregación | Línea con rombo vacío del lado del todo | Relación todo-parte en la que las partes pueden existir sin el todo. |
| Composición | Línea con rombo lleno del lado del todo | Relación todo-parte en la que la parte no puede existir sin el todo. |
| Generalización | Línea continua con triángulo vacío hacia la superclase | La subclase "es un" caso particular de la superclase y hereda de ella. |
| Realización | Línea discontinua con triángulo vacío hacia la interfaz | La clase implementa los métodos de una interfaz. |
| Dependencia | Línea discontinua con flecha abierta | Una clase usa a otra de forma transitoria, por ejemplo como parámetro o variable local. |

*Tabla 1. Relaciones entre clases.*

Una clase puede relacionarse consigo misma, y puede haber más de una relación entre dos clases. En ese caso, predomina la relación más fuerte.

### Multiplicidad y navegabilidad

En los extremos de una asociación se indica la **multiplicidad**, es decir, cuántos objetos participan de la relación. Las notaciones más frecuentes son `1` (exactamente uno), `0..1` (cero o uno), `*` (cero o muchos) y `1..*` (uno o muchos).

La **navegabilidad** se indica con una flecha abierta y señala qué clase conoce a cuál. Por ejemplo, si un Cliente conoce a sus Pedidos pero un Pedido no conoce a su Cliente, la flecha apunta hacia Pedido.

### Ejemplo

En la Figura 3 se representa el dominio de una tienda. Comenzando desde la izquierda, un Cliente realiza muchos Pedidos. Cada Pedido se compone de líneas de pedido, que no existen sin él, y cada línea hace referencia a un Producto. Siguiendo hacia la derecha, el Pedido se paga con un medio de pago. A continuación, se observa que MedioDePago es una interfaz y que Tarjeta y Efectivo la realizan. Por lo tanto, el Pedido puede tratar a ambas de manera polimórfica sin conocer cuál es la concreta.

![Figura 3. Diagrama de clases de un pedido en una tienda.](figuras/clases.png)

## ¿Qué es un diagrama de objetos?

El **diagrama de objetos** modela el sistema en un momento y con un estado concretos. Es como sacarle una foto al sistema en un instante de tiempo.

### Elementos principales

- **Objetos:** instancias que existen en ese instante. Se rotulan con `nombre: Tipo` subrayado y muestran los valores de sus atributos.
- **Enlaces:** relaciones entre los objetos. Son instancias de las asociaciones del diagrama de clases.

En la Figura 4 se muestra una posible foto del sistema de la Figura 3. Comenzando desde la izquierda, el objeto ana es un Cliente que realiza el pedido1. Este pedido contiene dos líneas, una por cada producto, y se paga con la tarjeta t1.

![Figura 4. Diagrama de objetos de un pedido en un instante.](figuras/objetos.png)

## ¿Qué es un diagrama de secuencia?

El **diagrama de secuencia** permite visualizar una interacción particular entre objetos. Se destacan el orden y la temporalidad de los mensajes enviados y recibidos.

### Elementos principales

- **Línea de vida:** representa la existencia de un participante a lo largo del tiempo. Se dibuja como una línea vertical discontinua debajo de su cabecera.
- **Activación:** rectángulo sobre la línea de vida que indica el período en el que el participante está ejecutando una operación.
- **Mensajes:** comunicaciones entre participantes. Se rotulan con el nombre de la operación y sus argumentos, por ejemplo `pagar(total)`.

El tiempo transcurre de arriba hacia abajo. Importa el orden de los mensajes sobre cada línea de vida; la distancia entre ellos no tiene significado.

### Tipos de mensaje

- **Sincrónico:** línea continua con punta rellena. El emisor espera la respuesta antes de continuar.
- **Asincrónico:** línea continua con punta abierta. El emisor continúa sin esperar.
- **Respuesta:** línea discontinua con punta abierta. Devuelve el control o un resultado al emisor.
- **A sí mismo:** el mensaje sale de una línea de vida y vuelve a la misma.
- **Creación:** línea discontinua con punta abierta que llega a la cabecera del objeto nuevo, con el estereotipo «create».
- **Destrucción:** una X al final de la línea de vida del objeto destruido.

### Elementos de control

Las estructuras de control se representan con **fragmentos**, rectángulos que enmarcan una parte de la interacción y llevan un operador en la esquina superior izquierda:

- **loop:** repite el contenido mientras se cumpla la guarda, escrita entre corchetes.
- **alt:** representa alternativas. Se ejecuta a lo sumo uno de los operandos, el primero cuya guarda es verdadera, y `[else]` cubre el caso contrario.
- **opt:** el contenido se ejecuta solo si la guarda es verdadera.

### Ejemplo

En la Figura 5 se representa la confirmación de un pedido. Comenzando desde la izquierda, el Cliente envía el mensaje `confirmar()` al Pedido. A continuación, el Pedido calcula el total: por cada línea, le pide su subtotal y recibe el monto como respuesta, lo que se indica con el fragmento loop. Por último, el Pedido envía `pagar(total)` al medio de pago y recibe `true` como respuesta.

![Figura 5. Diagrama de secuencia para confirmar un pedido.](figuras/secuencia.png)

## ¿Qué es un diagrama de despliegue?

Una solución completa está formada por varias aplicaciones que corren en distintas máquinas. No existe un estándar universal para comunicarla: entre los más usados se encuentran UML, el modelo C4 y los diagramas escritos como código. En el curso se utiliza UML, con algunas libertades que se aclaran en cada caso.

El **diagrama de despliegue** muestra en qué infraestructura corre cada parte del sistema.

### Elementos principales

- **Nodo:** infraestructura con capacidad de procesamiento, memoria y disco, como un servidor o la computadora del usuario. Se representa con una caja tridimensional.
- **Componente:** software con su propio ciclo de vida, como una aplicación o una base de datos. Se ubica dentro del nodo en el que se ejecuta.
- **Conexiones:** líneas entre componentes rotuladas con el protocolo de comunicación.

Un despliegue consiste, entonces, en asignar componentes a nodos. Los sistemas externos se pueden dibujar sin su nodo, ya que su infraestructura no es parte del sistema que se diseña. A su vez, en el curso se representa la base de datos con un cilindro, aunque UML no define ese símbolo.

### Ejemplo

En la Figura 6 se representa el despliegue de la tienda. Comenzando desde la izquierda, el navegador corre en la computadora del usuario y se comunica por HTTPS con la aplicación de pedidos, que corre en un servidor de aplicación. Siguiendo hacia la derecha, la aplicación accede por TCP/IP a la base de datos, que corre en un servidor propio. Por último, la aplicación se comunica por HTTPS con EmepePagos, un sistema externo que se dibuja sin su nodo.

![Figura 6. Diagrama de despliegue de una tienda.](figuras/despliegue.png)

Separar la aplicación y la base de datos en dos nodos tiene ventajas: cada parte se puede escalar y reemplazar por separado, y una falla en una no afecta a la otra. A cambio, se agrega la red entre ambas, con su latencia y sus posibles fallas. Este tipo de decisión, en la que se gana algo a cambio de otra cosa, se repite en todas las clases de arquitectura.

## ¿Qué es un diagrama de componentes?

El **diagrama de componentes** muestra los módulos de un sistema como cajas negras y las dependencias entre ellos. Cada componente expone lo que ofrece y declara lo que necesita a través de interfaces.

- **Interfaz provista:** se representa con un círculo. Es lo que el componente ofrece a los demás.
- **Interfaz requerida:** se representa con un semicírculo. Es lo que el componente necesita de otro.

En la Figura 7, el componente Stock provee la interfaz ConsultaStock y el componente Pedidos la requiere. Por lo tanto, Pedidos depende de la interfaz y no de la implementación interna de Stock.

![Figura 7. Diagrama de componentes con una interfaz provista y una requerida.](figuras/componentes.png)

## Consideraciones para el curso

- En el primer cuatrimestre se deben dominar el diagrama de clases, el de objetos, el de secuencia y el de despliegue. Siempre se realiza, como mínimo, un diagrama de clases y uno de secuencia.
- Cada diagrama elige un nivel: el dominio (clases, objetos y secuencias entre objetos), la aplicación (componentes y los mensajes entre ellos) o la infraestructura (nodos y redes). Mezclar en un mismo diagrama objetos del dominio con nodos es un error.
- Los nombres de los mensajes y de los componentes deben ser claros, y los parámetros de los métodos no se deben dejar vacíos.
- Con la información que brinda el enunciado se debe intentar completar los diagramas. En todos ellos se pueden sumar notas explicativas.
- UML es flexible y no existe una única solución correcta. Sin embargo, si se mezclan técnicas y se pierde coherencia, es probable que la solución no sea correcta.
- Los parcialitos teóricos se complementan con estos diagramas, por lo que se recomienda tenerlos bien estudiados desde ahora.

### Herramientas para diagramar

Se recomienda utilizar un software de diagramado, como Draw.io, Lucidchart o Miro. También es posible utilizar lenguajes de marcado ligero y de modelado, como Mermaid, que permite escribir el diagrama como texto. Resulta más complejo de utilizar que un software de diagramado.

## Resumen

Un diseño está condicionado por recursos finitos (CPU, memoria, entrada y salida, y red), por abstracciones que dejan ver sus detalles, por la concurrencia y por la comunicación entre aplicaciones. UML es un lenguaje común para comunicar ese diseño, y cada uno de sus diagramas ofrece una vista distinta del mismo sistema. El diagrama de clases describe la estructura: clases, atributos, métodos y relaciones. El diagrama de objetos muestra una foto del sistema en un instante, con objetos y enlaces concretos. El diagrama de secuencia describe una interacción entre objetos a lo largo del tiempo mediante mensajes. El diagrama de despliegue muestra en qué nodos corre cada componente, y el de componentes, las interfaces que se proveen y se requieren. Todos deben ser claros, coherentes entre sí y consistentes con la implementación.

## Referencias

- Booch, G., Rumbaugh, J. y Jacobson, I. *El lenguaje unificado de modelado* (2.ª ed.).
- Rumbaugh, J., Jacobson, I. y Booch, G. *El lenguaje unificado de modelado: manual de referencia* (2.ª ed.).
- Alhir, S. S. (2003). *Learning UML*. O'Reilly.
- Fowler, M. (2002). *Patterns of enterprise application architecture*. Addison-Wesley.
- Spolsky, J. (2002). *The law of leaky abstractions*. Joel on Software.
- Object Management Group. (2017). *OMG Unified Modeling Language (OMG UML), versión 2.5.1* (formal/17-12-05).
