# Atributos de calidad

## Objetivo

Utilizar los atributos de calidad para guiar y justificar las decisiones de diseño, y escribirlos como escenarios verificables.

## Introducción

Que un sistema haga lo que se le pide no alcanza: también importa cómo lo hace. Qué tan rápido responde, cuánto tiempo está disponible, cuánto cuesta modificarlo o cómo se comporta cuando crece la cantidad de usuarios son decisiones de diseño. En este apunte se presentan los atributos de calidad que se utilizan en el curso, cómo se mejora cada uno y cómo se escriben para poder verificarlos.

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

Los atributos de calidad indican cómo debe comportarse el sistema, no qué debe hacer. Se escriben como escenarios verificables y siempre implican un compromiso entre ellos: mejorar uno suele empeorar otro, y la prioridad depende de cada sistema.

## Referencias

- ISO/IEC 9126-1. (2001). *Software engineering: product quality. Part 1: quality model*.
- ISO/IEC 25010. (2011). *Systems and software quality requirements and evaluation (SQuaRE): system and software quality models*.
- Bass, L., Clements, P. y Kazman, R. (2021). *Software architecture in practice* (4.ª ed.). Addison-Wesley.
