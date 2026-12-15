# Conceptos básicos

## Objetivo

Presentar los factores que condicionan el diseño de un sistema: los recursos finitos sobre los que corre, las abstracciones que utiliza, la concurrencia y la comunicación con otras aplicaciones.

## Introducción

Diseñar un sistema implica pensar en sus partes, en cómo se relacionan y en cómo colaboran para resolver un problema. Ese diseño no ocurre en el vacío: el software corre sobre recursos limitados, comparte esos recursos con otros procesos y se comunica con otras aplicaciones a través de una red. Por lo tanto, antes de dibujar el primer diagrama conviene conocer qué condiciona a un diseño.

Todos los ejemplos pertenecen al mismo dominio: un pedido en una tienda.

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

## Resumen

Un diseño está condicionado por recursos finitos (CPU, memoria, entrada y salida, y red), por abstracciones que dejan ver sus detalles cuando fallan o se vuelven lentas, por la concurrencia y por la comunicación entre aplicaciones. Por eso, antes de diseñar conviene preguntar cómo es la demanda, qué recursos necesita la aplicación y qué tiempo de respuesta se espera.

## Referencias

- Fowler, M. (2002). *Patterns of enterprise application architecture*. Addison-Wesley.
- Spolsky, J. (2002). *The law of leaky abstractions*. Joel on Software.
- IETF. (2022). *RFC 9110: HTTP semantics*.
