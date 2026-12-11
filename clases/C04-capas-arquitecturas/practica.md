# Práctica: arquitectura en capas y escalado

## Objetivo

Aplicar el diseño por capas y las arquitecturas presentadas en la clase a un caso similar a los de los parciales, y verificar las decisiones con un simulador.

## Enunciado

ReservaCancha es una aplicación web para reservar canchas de pádel en un club.

- Los jugadores consultan las canchas y los horarios disponibles, y reservan pagando una seña con EmepePagos, un sistema externo.
- La administración del club genera reportes de ocupación y de facturación.
- Actualmente todo se ejecuta en una sola aplicación con una base de datos.

Los domingos a las 18 h se habilitan las reservas de la semana siguiente. A esa hora la aplicación se vuelve lenta y algunos jugadores reciben errores. En paralelo, la administración genera sus reportes.

## Ejercicio 1: arquitectura

1. Indicar cuál puede ser el problema. Plantear dos hipótesis y explicar cómo se verificaría cada una.
2. Proponer un cambio de arquitectura de los vistos en clase que lo resuelva. Diagramarlo y justificar por qué resuelve el problema, en términos de atributos de calidad.

## Ejercicio 2: secuencia por capas

Realizar el diagrama de secuencia de alto nivel del caso de uso **Reservar cancha**: el jugador elige una cancha y un horario; se verifica que la cancha esté libre en ese horario, se cobra la seña con EmepePagos y se registra la reserva.

- No es necesario modelar todos los mensajes del dominio.
- Deben aparecer los elementos de la arquitectura en capas, indicando a qué capa pertenece cada uno.
- Ningún mensaje puede tener parámetros vacíos, y ningún dato puede aparecer sin haberse obtenido antes.

## Ejercicio 3: encontrar los errores

En la Figura 1 se presenta una resolución del Ejercicio 2. Identificar todos los errores.

![Figura 1. Una resolución con errores.](figuras/p_errores.png)

## Desafíos en el simulador

Los tres desafíos se resuelven en Nodarium, un simulador de arquitecturas desarrollado por Gastón Prieto. Cada enlace abre el escenario ya armado. Antes de modificar nada, se debe escribir qué se espera que ocurra; después, se debe explicar la diferencia con lo observado utilizando atributos de calidad.

- **Desafío 1: el monolito.** [Abrir el escenario en el simulador](https://nodarium.shichi.app/play#g=N4KABGBEBuCmBOBnAlgewHaQFxgIwBpwoBzeAQwAcALbMUCCSdVAE1kVoG0iG6feoyFrUgArAK7EyLVPHaRCAhpAAuATwqwRAYwA2yWOhUL+vSBVQoVaTDnpLlAD1oAGRQ8ZrXphgF93SpDaGABmyMS09h5MZAC2WjiQAFKS0rLyAQ6Q4hS0KvDisJmBANbI6MKJcgCOhYjGxQKQ5CoJYADMjWaxyM443B68UYOM0GS6hSIA9HKICGMcXVkA7rDhVMY47T5K-jsCwyMw45OJU9pk6NpUZIv7gavrm2AArPd+7wC6S4xzFQDCqHERloBHekAARuIkCoAMrIABebQATG5weI5khQT8oGRxCoaIldKhiOVIPtfD49kpDsohCJpD10Mh6uRtDYTNF1JodPpDA19uZLMhrBhIuC+mA0UcvDhcKiKUsgqFwuKjug4m1IABBFhMln5MjsgDPmBx2VyOHyhXNZQqIhqdQFRxabTBRx6koGIz4PuUYwmWpmsAs8Fadz9jEexA2oPeEEpI2+4L+LEBwOe7sGkOh9XhSNoqPNGIQHDl5rxBJExNJmApVMatMY9MSlAoAFpZvMjZdrmROVluVrMdBkNotEqLFYOXYJYWXtLs7KpYrBcF0GEIrP1ZqRNqKBQwAAldjd-69m4D6I5PIFIrgijwVDjxAodDEAAqyHitAXi+iFwUEaIrLgALOatSwIUACyZCSrg-5ZLErBakB5C6LosC6FeWQQrANyjrIIjkh4iYCNSByCi2UAsBCnanvACw4WYQ4iCwZAqGQEK3BOgpTiKM6+tmkp-uay4uKuAEqluQnRBqP6JAAIgAQseDFMba5SVFAci6BxNjjMxTQ3lad7mo+z7sG+n7fm6LiIYEgHAeotAABwQYUMFwaCEmkVS-DJmYsAsMQ8j9D4TaCNpYipDIsztm29Ejj2VyXkqiBAvA44iBIUhxRkgqcfAoXPJAiVdoxKV9iR5GNlR0WMuUBpsjYCUHkl3YXKl-bpZl2WtnqTWssBYpKkVJUMu1FVjF11UNhF9WTR201VTc7a0R1lURlkGXQv1uJTepq09YVZDFbApUbStHD+bwnxEJSvhAA). Subir la tasa de pedidos de Administración de 1 a 4. Observar qué les ocurre a los jugadores y dónde se forma la cola.
- **Desafío 2: el LB-Cluster.** [Abrir el escenario en el simulador](https://nodarium.shichi.app/play#g=N4KABGBEBuCmBOBnAlgewHaQFxgIwBpwoBzeAQwAcALbMUCCSdVAE1kVoG0iG6feoyFrUgArAK7EyLVPHaRCAhpAAuATwqwRAYwA2yWOhUL+vSBVQoVaTDnpLlAD1oAGRQ8ZrXphgF93SpDaGABmyMS09h5MZAC2WjiQAFKS0rLyAQ6Q4hS0KvDisJmBANbI6MKJcgCOhYjGxQKQ5CoJYAAcjWaxyM443B68UYOM0GS6hSIA9HKICGMcXVkA7rDhVMY4AMw+Sv67AsMjMOOTiVPaZOjaVGSLB4Gr65tgAKwPfh8AukuMcxUAYVQ4iMtAIH0gACNxEgVABlZAALzaACY3BDxHMkGDflAyOIVDRErpUMRypADr4fPslEdlEIRLpISZoupNIzUNIALSQ8ZXbQIFlZCxWGyRCF9MAo17o45eHAuSlLIKhcLi47oOJtSAAGQAQkLojk8gUihDxsRZMhCbERPBgRUufbIeTcZAqLBxoSAR7tCUODgQuM5m76sg-fKwEHdHNKdTGnTGAzEpQKFzcIammztVjoOGtMqRdaxXYJbQZbLBpBI4qPDSssF0GEIqWNVqRABBCgUPCZwLGnD5Qpuij2gWIFDoYgAFWQ8XLLkr0UuFDI2mtkYALG7arBCgBZMiS3BLrKxVja1fkXS6WC6PtNSGwW552QiCl1+M+ROCSp47tciiD6MNmIi5vmwFQEW1gYOqVaShWbqRrgaJKgcKpNmqrZVpq86JF2PZAW6A5gEOZrHKOqDjpOM5zm0iEQiua4brQ24QruB5HmCp6BOebAiFe4y3vebpPi+aDwO+cZ7Am6HJv+aZbJBqgaDm8wQYWljFrB2HRAhi5IbQKKbrWDj1oEjbNnB0S4dqBFgEpxG5IOpojmO7A0bOeFvAZjGUMx6isTuhSccePFNHxl5kNewmQYwYlkK+kmJB+ZlfrScl-pALCQk67DzHcymgYkLBkCoZC8nMynQSWfDHJKADsMqGQqaHLqqLZ1Th7aJAAInqYAAEr5fACxxVAZQVHad5lTY4zjdkzmka5EKUdR5S0d5uDNX5q7roFOAosFe6wIeYXSQIVK8D8-CQLALDEPI-TfplIgSFIMizFyTLKYgwLwAKb2pJ9GToeV8CPS8kA-elhyvcSuWpumv3-YDCNFdFkMiEjGaw0M8NQEyXJI0R6F-TCaOE8yyrg1jKYAUBeMMD+kDydDiMAY5ZOo9qP005jsBQ0jSlMxALNszjXI5XluaFcq5MA9qOMYxDgsiNLswFRwotdYEEsM1LuWa6NcvcxTSsMyrdNQBrI1jTr4tZcLhsy1rKPm9jnNW2rJVG3bhXUvwXxEFSvhAA). Apagar App 2 desde el inspector, primero sin health checks y luego con ellos activados en el balanceador. A continuación, subir la tasa de pedidos de los jugadores hasta que algún componente se sature e identificar cuál.
- **Desafío 3: especializar.** [Abrir el escenario en el simulador](https://nodarium.shichi.app/play#g=N4KABGBEBuCmBOBnAlgewHaQFxgIwBpwoBzeAQwAcALbMUCCSdVAE1kVoG0iG6feoyFrUgArAK7EyLVPHaRCAhpAAuATwqwRAYwA2yWOhUL+vSBVQoVaTDnpLlAD1oAGRQ8ZrXphgF93SpDaGABmyMS09h5MZAC2WjiQAFKS0rLyAQ6Q4hS0KvDisJmBANbI6MKJcgCOhYjGxQKQ5CoJYABsjWaxyM443B68UYOM0GS6hSIA9JQUU3KICGMcXVkA7rDhVMY4AMw+Sv4HAsMjMOOTiTMUc9pk6NpUZCvHgRtbO2AArK9+vwC6q0YiwqAGFUOIjLQCL9IAAjcRIFQAZWQAC82gAmNyw8SLJDQoFQMjiFQ0RK6VDEcqQY6+HxHJSnZRCETSHroZD1cjaGwmaLqTQ6fSGBrHcyWZDWDCRWF9MA4s5eHC4bF01ZBULhWVndBxNqQACCLA5XPyZF5AGfMETsrkcPlCrayhURDU6mKzi02jCzj15QMRnwg8oxhMDTMTeV5rALPBWi8Q4x3sRttDfhB6SNAbCQSxwZDPr7BvDEfVURjaNjbXiEBwVbaSWSRJTqZg6QzGszGKzEoYCio0vB+VlBQa5HAkLAALQUeCoRxeDUWKx8uxyqtfRUl5UK9Xi4LoMIRde6-UiACi6AHQ5H0RyeQKRVhTfJUGY6C0tu9ABlkD1Pm3aI7keA1UBCEI7yyKgpQAJTIVpXAAOgADltO4KAtKVdy3W0VBUXRXHQi0qFgMg4V0WAAAUEKoeswEDM4pnqBDkG0Wlsw7Q4u3FXtiRuacJCkGQFigswxxEfFoDYr9xRXKU12DEt5S3ICsl3Fx92ArUTyU6I9XiERDRuMAhKHDJcXtMBHWfM451QbR2BQdBiAAFX-NpVOIzDeXUWhOlhWpYEKABZMh5VwNTAliVgDUw8hdEowjbThWAnmk2QRA4hwswERkTl4yp+Ioad2XKM0eT5DUJMSKSZLE5R5OlWw9KyFSXCippd1VTSPHywJD2PHUSwMg1jIoMAys5bksOtBqzAfB0n1tezHMQZy3I86EvNhDCsL8nBMVtILQvC6FOu6WKRHi8Ykvm5RUvStBh0SbLDk7Hxu0EIrIBYOFpwWJZnnu1QNANFgEPI55ZOiJrFK+xh5QAdlw2ENK0rJBu1U8RvPRIABEACEwFg9ggcTEsXR+uRdFYjBxnuxhFus5bYVWpzyk2wyVQ67z9t3NDAsKU6It6nKGX4HMzFgFhiHkfpPsKkQzJE9hp37Ulbw1RAIXgRzldSVWKcCQd4Dlz5IA1wcRLevweOiPjICmiqsIwdXr01m3td1-XEmdmbeRlaqyDN2ALat28PqZJW+w963ZFKgSVfSY2mh1xFfagCOvfFU3zbZJPDZTkGCko4boip67aKouQwmcW0w0uKBrlyLi8vtrJHezhPZlKqNpvNQObXFdO9YNbvh2D0OLd7-3B6q8VS7aBGoErxJMLJGvYDrxmoEbiMptt3hcuPjvAkd3vk4Wac-oBsn4GWEHR8zp3C+E4up-zxJb8Bh-gajgqDsfqz37i7IeN9-q-0ft7DOBoQGmgDgvAUIcv5QB-vfR+EteD-CIPSXwQA). Subir la tasa de pedidos de Administración. Observar si afecta a los jugadores y comparar con el Desafío 1.

## Resolución propuesta

### Ejercicio 1

**Hipótesis.** Algunas hipótesis posibles son:

- La aplicación se satura por el pico de pedidos de los domingos: todos los procesos están ocupados, los pedidos esperan en cola y, cuando la cola se llena, se rechazan. Se verifica con métricas de la aplicación: utilización de CPU y de procesos, longitud de la cola y latencia de cada operación a esa hora.
- Los reportes de la administración compiten por los mismos recursos que las reservas. Se verifica comparando la latencia de las reservas con y sin reportes en ejecución, y midiendo cuánto tarda cada reporte.
- La base de datos es el cuello de botella, por ejemplo por consultas lentas de los reportes. Se verifica con el registro de consultas lentas y la utilización de la base de datos.

**Cambio de arquitectura.** En la Figura 2 se propone especializar los componentes. Un enrutador separa el tráfico: los pedidos de los jugadores van a un LB-Cluster de la aplicación de reservas y los de la administración, a una aplicación de reportes.

![Figura 2. ReservaCancha con componentes especializados.](figuras/p_solucion.png)

La propuesta mejora la escalabilidad, ya que la aplicación de reservas se puede replicar para el pico de los domingos sin replicar los reportes, y la disponibilidad, ya que la caída de un nodo no deja sin servicio a los jugadores. A su vez, un pico de reportes ya no afecta a las reservas. A cambio, aumenta la complejidad y el costo, la aplicación debe ser sin estado para poder replicarse, y la base de datos sigue siendo compartida: si es el cuello de botella, el problema persiste. En ese caso, se puede agregar una réplica de lectura de la base de datos para los reportes.

### Ejercicio 2

En la Figura 3 se presenta una resolución posible. El controlador recibe un pedido `POST /reservas` con la cancha, el horario y el medio de pago, y responde con el código 201 y un DTO de la reserva. Para simplificar, no se dibujan los repositorios de Jugador y de Cancha.

![Figura 3. Secuencia por capas de Reservar cancha.](figuras/p_secuencia.png)

Comenzando desde la izquierda, el controlador delega en el servicio. A continuación, el servicio obtiene las reservas de la cancha para ese día y crea la Agenda con ellas. Siguiendo hacia la derecha, la Agenda verifica que no haya superposición y crea la reserva. Por último, el servicio cobra la seña a través de EmepePagosClient y, si el cobro se aprueba, guarda la reserva.

### Ejercicio 3

1. Ningún participante indica la capa a la que pertenece.
2. El controlador accede directamente a la base de datos: no hay servicio ni repositorio.
3. El mensaje `reservar()` no tiene parámetros: no se indica qué cancha ni qué horario.
4. El dominio muestra información en pantalla, que es responsabilidad de la presentación.
5. Falta el cobro de la seña y la reserva no se guarda.

### Desafíos

- **Desafío 1:** con la tasa de Administración en 4, la aplicación se acerca a su capacidad máxima. La cola se forma en la aplicación, y la latencia de los jugadores crece aunque ellos no hayan cambiado su comportamiento. En un monolito, todas las funcionalidades comparten los mismos recursos.
- **Desafío 2:** sin health checks, el balanceador sigue enviando pedidos a App 2 y aproximadamente un tercio de ellos falla. Con health checks, App 2 sale de la rotación y los pedidos se reparten entre los nodos restantes. Al subir la tasa, el componente que se satura es la base de datos, mientras las aplicaciones todavía tienen capacidad libre: el cuello de botella se mueve.
- **Desafío 3:** al subir la tasa de Administración, se satura solo la aplicación de administración y los jugadores no se ven afectados. A diferencia del Desafío 1, cada componente escala y falla por su cuenta.
