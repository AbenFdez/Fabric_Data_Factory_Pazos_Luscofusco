# Grabar el vídeo de la demo

Lista para grabar la demo en Fabric por escenas. Sirve para incluirla en la presentación y como plan B si falla la red.

## Antes de grabar

- [ ] Capacidad F2 encendida.
- [ ] Sesiones de Spark cerradas ([cómo comprobarlo](GUIA_MONTAJE.md#cómo-saber-si-una-sesión-de-spark-está-cerrada)).
- [ ] En el dataflow del directo, consulta `resenas_por_pazo` borrada.
- [ ] Un primer mensaje enviado a Copilot, para que no salgan sugerencias con orígenes de otros proyectos.
- [ ] Chat del agente vacío (*Clear chat*).
- [ ] *No molestar* activado y zoom del navegador al 125 %.

En Mac: **Cmd + Shift + 5 → Grabar parte seleccionada**. Marca solo la ventana de Fabric, sin las pestañas del navegador.

## Escenas

Graba cada una por separado. Si una sale mal, se repite solo esa.

| Escena | Qué enseñar | Qué debe verse |
|---|---|---|
| 1 · Los datos | Dataflow del directo, consulta `resenas_origen` | Nombres distintos, teléfonos y la fila 28, `R0497` |
| 2 · Copilot | [Prompts 1 y 2](../dataflow/04_prompts_copilot.md) | Los cuatro problemas; seis pazos que suman 40 |
| 3 · Pipeline | Historial de `pl_luscofusco`. **No lo ejecutes** | Las tres actividades en verde |
| 4 · Agente | Las tres preguntas, sin vaciar el chat entre ellas | Souto Vello, calefacción y 3,82 |

Espera dos segundos quieta al empezar y al terminar cada escena: facilita el montaje.

## Al terminar

- [ ] Pausar la capacidad F2.
