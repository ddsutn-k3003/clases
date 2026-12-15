# Escenarios del simulador · Clase 4

Escenarios de la práctica de arquitectura para [Nodarium](https://nodarium.shichi.app/play), el simulador de Gastón Prieto ([código](https://github.com/gastonprieto/nodarium)).

Cada archivo `.arch` describe un escenario en el formato de texto de Nodarium. Para abrirlo: en el simulador, botón **Texto**, pegar el contenido y **Aplicar**. Las diapositivas de Arquitecturas de software y el PDF de la práctica tienen además un link que abre cada escenario directo.

| Archivo | Escenario |
| --- | --- |
| `1-monolito.arch` | ReservaCancha como una sola aplicación, con jugadores y administración |
| `2-lb-cluster.arch` | La misma aplicación replicada en tres nodos detrás de un load balancer |
| `3-especializacion.arch` | Un enrutador separa el tráfico de jugadores y de administración |
