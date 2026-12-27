# Guion de 20 minutos

Sesión sobre las **novedades de Fabric Data Factory presentadas en Microsoft Ignite 2026**.

Pensado como **charla completa de 20 minutos**, con unos 10 de demo. Si los 20 minutos son solo de demo, amplía los bloques 3, 4 y 5 con el montaje del Copy job y la evaluación de la IA.

**Idea que se tienen que llevar:** la IA no arregla los datos por ti. Data Factory permite prepararlos, clasificarlos y comprobarlos en el mismo flujo.

| Minuto | Bloque | En pantalla |
|---|---|---|
| 0:00 – 2:00 | 1 · El problema | Presentación |
| 2:00 – 5:00 | 2 · Novedades y arquitectura | Presentación |
| 5:00 – 7:00 | 3 · Ingesta incremental | SQL y Copy job |
| 7:00 – 10:00 | **4 · Novedad: preparar datos con el nuevo Copilot** | Dataflow Gen2 |
| 10:00 – 13:00 | 5 · De texto a columnas con IA | Dataflow Gen2 |
| 13:00 – 13:30 | 6 · Orquestación | Pipeline |
| 13:30 – 15:30 | 7 · Preguntas al agente | Agente de datos |
| 15:30 – 18:00 | 8 · ¿Nos fiamos? | Notebook 02 y presentación |
| 18:00 – 20:00 | 9 · Cierre y preguntas | Presentación |

## 1 · El problema

> «Este huésped ha puesto un 10 sobre 10. Y ha escrito: *"Un edificio con mucho encanto. El radiador de la habitación estaba helado y nadie lo arregló."* Si solo miro la nota, no me entero.»

No es un caso suelto: en otoño, **13 de los 17 huéspedes** que se quejaron del frío en ese pazo pusieron un 4 o un 5 sobre 5.

Qué poner en cada diapositiva: [material para la presentación](MATERIAL_PRESENTACION.md).

Es la reseña `R0497`. Presenta Pazos Luscofusco, una cadena hotelera constituida por seis pazos de Galicia, de Fisterra a Ribadeo y de Cambados al Courel: 4.000 reservas y 600 reseñas en cuatro idiomas. Empresa y datos ficticios.

**La historia de la cadena, en 30 segundos:**

> «Todo empieza con dos hermanos que heredan un pazo en ruinas en Fisterra. Todos les dicen que lo vendan, y ellos lo levantan. Después llegan otros cinco: uno con viñas, otro con un jardín de camelias, otro en el que había crecido una higuera en el salón. El último, en el Courel, se come el presupuesto, y deciden aguantar con la calefacción vieja un par de inviernos más. Quedaos con ese detalle.»

En el bloque 7, cuando el agente responda «calefacción», la historia se cierra sola.

## 2 · Novedades y arquitectura

- «Listos para IA» significa cuatro cosas: actualizados, limpios, con contexto y con permisos.
- Qué se presentó en Ignite 2026 para Data Factory: el nuevo Copilot en Dataflow Gen2, Mapping Data Flows y más destinos.
- Separa lo nuevo de lo que ya existía: Copy job y AI Prompt son anteriores.
- Enseña el recorrido: SQL y ficheros → Data Factory → lakehouse → agente.
- Di en voz alta qué está en vista previa. Está en [NOVEDADES.md](NOVEDADES.md).

## 3 · Ingesta incremental

1. Abre `sql/05_cambios_en_directo.sql` y ejecútalo: tres reservas nuevas y dos modificadas.

   ![Resultado del script: tres reservas nuevas y dos modificadas](capturas/directo-01-cambios-sql.png)

2. Lanza `cj_reservas`. La carga inicial tardó 41 segundos en el ensayo: aprovecha la espera para señalar la columna **Upper bound**, que es la última fecha copiada.
3. Enseña el resultado: **5 filas leídas en `reservas`, no 4.000**.

> «Aquí no hay CDC. Es una fecha de modificación. Es sencillo, pero tiene un precio: si alguien borra una fila, no nos enteramos. Por eso cancelamos y no borramos.»

## 4 · Novedad: preparar datos con el nuevo Copilot

1. Abre `df_resenas_directo` y enseña `resenas_origen` ([captura](capturas/61-directo-origen.png)): nombres distintos para el mismo pazo, notas de 1 a 5 y de 1 a 10, un teléfono.
2. Lanza los [prompts 1 y 2](../dataflow/04_prompts_copilot.md). Lee en voz alta la aprobación que pide, si aparece.
3. Comprueba el resultado: seis pazos y 40 reseñas ([captura](capturas/66-copilot-crea-consulta.png)). Señala que ha puesto los nombres en mayúsculas: cuenta bien, pero no es el nombre oficial.

> «Le he dicho en qué columnas mirar, no qué buscar. Ha encontrado los nombres, las dos escalas, los teléfonos y los cuatro idiomas. Y mirad esta: la reseña del 10 sobre 10 con el radiador helado. La misma con la que he empezado la charla.»

> «Esto es lo nuevo de Ignite. Copilot me ayuda a construir el flujo, pero quien comprueba el resultado soy yo.»

## 5 · De texto a columnas con IA

1. En el mismo dataflow, abre la función `fn_preparar_resenas`, escrita y revisada de antemano.
2. Pasa a `resenas_ia` y enseña `texto_seguro`.

> «Antes de llamar a la IA, quito los datos de contacto. Lo que no envío no tengo que protegerlo después. Y lo hace una regla fija, no la IA: siempre da el mismo resultado. Lo importante no se lo dejo a la IA.»

3. Enseña la columna de AI Prompt y su prompt: valores cerrados y respuesta en JSON.
4. Enseña el resultado de `fn_validar_ia`. Busca `R0497`: nota 5, sentimiento negativo, tema `calefaccion_agua`.

La vista previa puede tardar. Déjala cargada antes de empezar y no la refresques en directo.

## 6 · Orquestación

Abre el **historial** de `pl_luscofusco` ([captura](capturas/50-pipeline-ejecucion.png)). No lo ejecutes: tarda unos 4 minutos y vuelve a llamar a la IA 600 veces.

> «Mirad las horas: estas dos arrancan en el mismo segundo, porque no se necesitan. La tercera espera a las dos. Cuatro minutos, y nadie ha tenido que pulsar tres botones.»

## 7 · Preguntas al agente

1. *¿Qué pazo tuvo más quejas entre octubre y diciembre de 2026?* → Pazo do Souto Vello.
2. *¿De qué se quejan? Enséñame tres ejemplos.* → Calefacción y agua caliente ([captura](capturas/59-agente-pregunta-2.png)). No vacíes el chat entre preguntas: necesita recordar de qué pazo habláis.
3. *¿Qué nota media tiene ese pazo en el mismo periodo?* → 3,82 ([captura](capturas/60-agente-pregunta-3.png)).

Abre la consulta que ha generado para la primera respuesta, en **steps completed → Generated SQL** ([captura](capturas/58-agente-sql.png)). Unos segundos bastan.

> «No me lo creo porque suene bien. Me lo creo porque puedo ver de dónde sale.»

> «3,82. El Pazo do Solpor tiene un 3,81. Con la nota son iguales. Con el texto, uno tiene la calefacción rota.»

## 8 · ¿Nos fiamos?

Enseña la tabla de acierto de `02_evaluar_ia` ([captura](capturas/52-evaluacion-segunda.png)): **97,2 % en idioma, 100 % en sentimiento y 99,7 % en tema** en la última ejecución. Si vuelves a ejecutar el dataflow, repite el notebook y usa las cifras nuevas.

> «Parece magia, pero cuidado: son reseñas inventadas, cortas y con frases que se repiten. Con las vuestras acertará menos. Lo que os lleváis no es el porcentaje, es la forma de medirlo.»

> «Puedo medirlo porque los datos son sintéticos y sé la respuesta. Con datos reales, etiqueta a mano una muestra y haz lo mismo.»

**La IA no siempre contesta lo mismo.** En el ensayo se ejecutó dos veces el mismo prompt con las mismas reseñas:

| Reseña | Texto | 1.ª vez | 2.ª vez | Correcto |
|---|---|---|---|---|
| `R0035` | Las filloas del desayuno, inolvidables. | gallego | español | español |
| `R0009` | O estacionamento fica muito longe. | español | español | portugués |
| `R0031` | Voltaremos. A limpeza, de dez. | portugués | portugués | gallego |

Y también cambia el total: de 21 fallos de idioma en la primera ejecución completa a 17 en la segunda, sin tocar ni el prompt ni los datos.

> «¿Qué hemos mejorado entre una y otra? Nada. Por eso no me fío de una sola prueba.»

Los de la tabla son ejemplos sueltos de la vista previa, no el porcentaje de acierto. Las capturas son [la primera ejecución](capturas/ia-ejecucion-1.png) y [la segunda](capturas/28-dataflow-respuesta-ia.png).

> «Vio "filloas" y pensó que era gallego. Volví a preguntarle lo mismo y cambió de opinión. Por eso se mide.»

Antes de producción: procesar solo lo nuevo, vigilar el coste, revisar muestras y no basar un proceso crítico en funciones en vista previa.

## 9 · Cierre

- El dato que avisa puede estar en un texto que nadie lee.
- Limpia y protege antes de llamar a la IA; valida después.
- Todo está en el repositorio.

## Antes de salir

- [ ] Capacidad encendida al menos 30 minutos antes.
- [ ] SQL `05` **sin ejecutar** y Copy job al día.
- [ ] Vista previa del dataflow cargada y consulta `resenas_por_pazo` borrada, para crearla en directo.
- [ ] Nueva experiencia de Copilot activada, prompts probados hoy y un primer mensaje ya enviado, para que no se vean las sugerencias con orígenes de otros proyectos.
- [ ] Pipeline con una ejecución correcta en el historial.
- [ ] Las tres preguntas del agente probadas hoy, y el chat vacío (*Clear chat*).
- [ ] Acierto de la IA al día: coincide con la última ejecución del dataflow.
- [ ] Sesiones de Spark cerradas, salvo la del notebook que vas a enseñar ([cómo comprobarlo](GUIA_MONTAJE.md#cómo-saber-si-una-sesión-de-spark-está-cerrada)).
- [ ] Notificaciones apagadas y zoom del navegador al 125 %.
- [ ] Capturas de cada paso guardadas en el portátil.

## Plan B

| Si falla… | Haz esto |
|---|---|
| El Copy job tarda | Enseña la ejecución del ensayo en el historial |
| Copilot no responde o se equivoca | Enseña la captura del ensayo y sigue: el resto no depende de él |
| La IA no responde | Abre `silver.resenas_ia`, ya calculada |
| El agente no responde | Ejecuta la primera consulta de `agente/consultas_ejemplo.sql` en el SQL analytics endpoint |
| No hay red | Capturas del ensayo |
| No tuviste IA en ningún momento | Notebook `99_plan_b`, avisando de que la respuesta es **simulada** |
