# Patrones de diseño 1

## Objetivo

Repasar herencia, interfaces y polimorfismo, y utilizar los patrones Strategy, State, Facade y Adapter, que se aplican en el trabajo práctico desde la primera entrega.

## Introducción

Los patrones de diseño se apoyan en tres herramientas de la programación orientada a objetos: la herencia, las interfaces y el polimorfismo. Por lo tanto, antes de presentar los patrones se repasan esas herramientas.

A continuación, se presentan cuatro patrones. Para cada uno se describe el problema que resuelve, la solución, los roles que participan y su costo. Todos los ejemplos pertenecen al mismo dominio: un pedido en una tienda.

## Repaso: clases abstractas, interfaces y polimorfismo

Una Tarjeta y el Efectivo son medios de pago distintos, pero ambos entienden el mismo mensaje: `pagar(monto)`. Si ese contrato se expresa en un tipo común, quien paga no necesita saber con cuál de los dos está tratando.

- **Interfaz:** define solo el contrato, es decir, qué mensajes entiende un objeto. Una clase puede implementar varias interfaces.
- **Clase abstracta:** además del contrato, puede definir estado y comportamiento común. No se puede instanciar, y una clase hereda de una sola.

En la Figura 1 se observan ambos casos. A la izquierda, Tarjeta y Efectivo realizan la interfaz MedioDePago. A la derecha, Vendedor y Gerente heredan de la clase abstracta Empleado, que define el atributo sueldoBase y el método sueldo.

![Figura 1. Una interfaz y una clase abstracta.](figuras/repaso.png)

El **polimorfismo** es la capacidad de enviar el mismo mensaje a objetos de clases distintas y que cada uno responda a su manera. El objeto que envía el mensaje no pregunta de qué clase es el receptor:

```java
List<MedioDePago> medios = List.of(new Tarjeta(), new Efectivo());
for (MedioDePago medio : medios) {
    medio.pagar(monto);   // cada uno sabe cómo hacerlo
}
```

### Heredar o componer

- **Herencia:** expresa una relación "es un". Se decide al compilar y no cambia: un Vendedor es un Empleado durante toda su vida.
- **Composición:** expresa una relación "tiene un". Se puede cambiar durante la ejecución: un Pedido tiene un medio de pago y puede reemplazarlo por otro.

Cuando lo que varía es un comportamiento, conviene componer. Todos los patrones de este apunte se basan en esa idea.

## ¿Qué es un patrón de diseño?

Un **patrón de diseño** es una solución probada a un problema que se repite, más allá de un dominio en particular. Se describe con cuatro elementos:

- **Nombre:** permite hablar del diseño en una palabra.
- **Problema:** indica en qué situación aparece.
- **Solución:** describe la estructura y los roles que participan.
- **Consecuencias:** indican qué se gana y qué se paga al aplicarlo.

Es importante tener en cuenta que casi todo patrón agrega complejidad. Saber cuándo no aplicarlo es tan importante como saber aplicarlo. El resto de los patrones se estudia en el segundo cuatrimestre.

## Strategy

### Problema

Un pedido calcula el costo de su envío según el tipo de envío elegido:

```java
public Decimal costoEnvio() {
    if (tipoEnvio.equals("MOTO"))    return distanciaKm() * 450;
    if (tipoEnvio.equals("CORREO"))  return 3000 + pesoKg() * 800;
    if (tipoEnvio.equals("RETIRO"))  return 0;
    throw new IllegalStateException("Tipo de envío desconocido");
}
```

Si se agrega un tipo nuevo, como el envío por drone, se debe modificar el método completo, y lo mismo ocurre cada vez que aparezca otro. Por lo tanto, la clase Pedido cambia por razones que no le corresponden.

### Solución

**Strategy** encapsula cada variante de un algoritmo en un objeto propio, detrás de una interfaz común. El objeto que necesita el algoritmo conoce a una estrategia y le delega el cálculo.

En la Figura 2, el Pedido conoce un Envio y delega en él con `envio.costo(this)`. Cada forma de envío es una clase que realiza la interfaz. Agregar el envío por drone consiste en crear una clase nueva, sin modificar Pedido.

![Figura 2. Strategy aplicado al costo de envío.](figuras/strategy.png)

### Roles

| Rol | En el ejemplo | Responsabilidad |
| --- | --- | --- |
| Contexto | Pedido | Conoce una estrategia y le delega el cálculo, sin saber cuál es. |
| Estrategia | Envio | Define la interfaz común a todas las variantes. |
| Estrategia concreta | EnvioMoto, EnvioCorreo | Implementa una variante del algoritmo. |
| Cliente | Quien crea el pedido | Elige la estrategia y se la asigna al contexto. |

*Tabla 1. Roles de Strategy.*

Elegir la estrategia y ejecutarla son dos momentos distintos, que suelen ocurrir en lugares distintos del código.

### Consecuencias

- Se pueden agregar variantes sin modificar el contexto, y cada algoritmo queda encapsulado y se puede probar por separado.
- La estrategia se puede cambiar durante la ejecución.
- A cambio, aumenta la cantidad de clases, el cliente debe conocer las estrategias para elegir una, y la interfaz común puede quedar demasiado genérica.

## State

### Problema

Un pedido tiene un ciclo de vida: se crea pendiente, se confirma, se despacha y se entrega. Mientras no se haya despachado, se puede cancelar. En la Figura 3 se representan esos estados y sus transiciones.

![Figura 3. Estados de un pedido.](figuras/estados.png)

Lo que se puede hacer con el pedido depende de su estado: un pedido despachado no se puede cancelar y uno cancelado no se puede despachar. Sin un patrón, cada método consulta el estado:

```java
public void cancelar() {
    switch (estado) {
        case "PENDIENTE", "CONFIRMADO" -> estado = "CANCELADO";
        case "DESPACHADO" -> throw new NoSePuede("ya salió");
        case "CANCELADO"  -> throw new NoSePuede("ya estaba cancelado");
    }
}
```

Cada estado nuevo obliga a recorrer todos los métodos, y las reglas de un mismo estado quedan repartidas en todo el código.

### Solución

**State** representa cada estado con un objeto propio, detrás de una interfaz común. El objeto principal delega en su estado actual, y es el estado quien decide la transición.

En la Figura 4, el Pedido conoce su EstadoPedido y le delega cada operación. Cada estado concreto implementa las operaciones según sus reglas.

![Figura 4. State aplicado al ciclo de vida de un pedido.](figuras/state.png)

```java
public class Confirmado implements EstadoPedido {
    public void despachar(Pedido p) { p.setEstado(new Despachado()); }
    public void cancelar(Pedido p)  { p.setEstado(new Cancelado()); }
    public void confirmar(Pedido p) { throw new NoSePuede("ya está confirmado"); }
}
// en Pedido
public void cancelar() { estado.cancelar(this); }
```

### Diferencia con Strategy

Los diagramas de clases de Strategy y de State son casi iguales. La diferencia está en quién produce el cambio:

- En **State**, el objeto cambia de estado como consecuencia de su propio comportamiento: confirmar un pedido lo pasa a Confirmado.
- En **Strategy**, la variante la elige alguien externo. Si el estado se cambia desde afuera con un *setter*, se trata de una estrategia.

### Consecuencias

- Las reglas de cada estado quedan en un solo lugar y las transiciones quedan explícitas.
- Se pueden agregar estados sin modificar los existentes.
- A cambio, se necesita una clase por estado. Si los estados casi no modifican el comportamiento, el patrón es un sobrediseño: no todo lo que tiene una secuencia de estados lo necesita.

## Facade

### Problema

Confirmar un pedido requiere coordinar cuatro subsistemas: stock, pagos, facturación y envíos. Si cada cliente que quiere confirmar un pedido los invoca directamente, debe conocer los cuatro y el orden correcto en que se llaman.

### Solución

**Facade** ofrece un punto de entrada simple a un subsistema complejo. La fachada sabe en qué clases delegar cada pedido, mientras que los subsistemas no la conocen.

En la Figura 5, el PedidoController solo conoce a GestorDePedidos, que coordina los cuatro subsistemas.

![Figura 5. Una fachada sobre los subsistemas de un pedido.](figuras/facade.png)

### Roles y consecuencias

- **Cliente:** quiere utilizar una funcionalidad del subsistema.
- **Fachada:** ofrece una interfaz simple y delega en las clases que corresponden.
- **Subsistema:** realiza el trabajo y no sabe que la fachada existe.

Se gana un bajo acoplamiento entre los clientes y el subsistema. Sin embargo, si la fachada acumula operaciones sin relación entre sí, termina convertida en una clase que conoce todo el sistema. La capa de servicios, que se estudia en el apunte de arquitecturas, es una fachada sobre el dominio.

## Adapter

### Problema

El dominio calcula envíos a través de la interfaz Envio. Se quiere utilizar la biblioteca de un correo, CorreoVeloz, que resuelve la cotización pero ofrece otra interfaz: `cotizar(cp, gramos)`, que devuelve una Tarifa. La biblioteca no se puede modificar.

### Solución

**Adapter** convierte la interfaz de una clase en otra que el cliente espera. El adaptador realiza la interfaz propia y, por dentro, utiliza la clase ajena.

En la Figura 6, EnvioCorreoVeloz realiza Envio. Cuando recibe `costo(pedido)`, obtiene el código postal y el peso del pedido, invoca `cotizar` y convierte la Tarifa en un importe.

![Figura 6. Un adaptador para la biblioteca de CorreoVeloz.](figuras/adapter.png)

### Roles y consecuencias

- **Objetivo:** la interfaz que entiende el dominio. En el ejemplo, Envio.
- **Adaptable:** la clase útil pero con otra interfaz. En el ejemplo, CorreoVelozApi.
- **Adaptador:** cumple con el objetivo utilizando al adaptable. En el ejemplo, EnvioCorreoVeloz.

No toda biblioteca necesita un adaptador. Vale la pena cuando la interfaz ajena puede cambiar, o cuando hay varias implementaciones posibles detrás de la misma interfaz propia.

Un error frecuente consiste en envolver un servicio externo en una clase llamada "Adapter" que expone las mismas operaciones que el servicio. Si no existe una interfaz propia que cumplir, no hay nada que adaptar: esa clase es una fachada del servicio externo.

## Consideraciones para el curso

- Antes de aplicar un patrón se debe identificar el problema que resuelve. Un patrón aplicado sin ese problema solo agrega complejidad.
- En el trabajo práctico, la entidad principal tiene una máquina de estados: es el lugar natural para aplicar State.
- Strategy aparece en las reglas de negocio que cambian según un tipo o una configuración, Facade como punto de entrada a cada parte del sistema y Adapter al integrar un servicio externo con otra interfaz.
- En los diagramas de clases, el patrón aplicado debe ser reconocible: los nombres de las clases y los métodos deben reflejar los roles.

## Resumen

Las interfaces, las clases abstractas y el polimorfismo permiten tratar de la misma forma a objetos distintos, y la composición permite cambiar un comportamiento durante la ejecución. Sobre esa base, un patrón de diseño es una solución con nombre a un problema que se repite. Strategy encapsula variantes de un algoritmo que elige alguien externo. State representa cada estado con un objeto que decide sus propias transiciones. Facade ofrece un punto de entrada simple a un subsistema. Adapter convierte una interfaz ajena en la que espera el dominio. Todos tienen un costo, y se aplican solo cuando el problema está presente.

## Referencias

- Gamma, E., Helm, R., Johnson, R. y Vlissides, J. (1994). *Design patterns: elements of reusable object-oriented software*. Addison-Wesley.
- Shvets, A. (2019). *Dive into design patterns*. Refactoring.Guru.
