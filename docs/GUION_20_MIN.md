# Guion de 20 minutos

Pensado como **charla completa de 20 minutos**, con unos 10 de demo. Si los 20 minutos son solo de demo, amplía los bloques 3 y 4 con el montaje del Copy job y la evaluación de la IA.

**Idea que se tienen que llevar:** la IA no arregla los datos por ti. Data Factory permite prepararlos, clasificarlos y comprobarlos en el mismo flujo.

| Minuto | Bloque | En pantalla |
|---|---|---|
| 0:00 – 2:00 | 1 · El problema | Presentación |
| 2:00 – 5:00 | 2 · Novedades y arquitectura | Presentación |
| 5:00 – 8:00 | 3 · Ingesta incremental | SQL y Copy job |
| 8:00 – 12:00 | 4 · De texto a columnas con IA | Dataflow Gen2 |
| 12:00 – 13:00 | 5 · Orquestación | Pipeline |
| 13:00 – 15:30 | 6 · Preguntas al agente | Agente de datos |
| 15:30 – 18:00 | 7 · ¿Nos fiamos? | Notebook 02 y presentación |
| 18:00 – 20:00 | 8 · Cierre y preguntas | Presentación |

## 1 · El problema

> «Este huésped ha puesto un 10 sobre 10. Y ha escrito: *"Un edificio con mucho encanto. El radiador de la habitación estaba helado y nadie lo arregló."* Si solo miro la nota, no me entero.»

Es la reseña `R0497`. Presenta Pazos Luscofusco: seis hoteles, 4.000 reservas y 600 reseñas en cuatro idiomas. Empresa y datos ficticios.

## 2 · Novedades y arquitectura

- «Listos para IA» significa cuatro cosas: actualizados, limpios, con contexto y con permisos.
- En Ignite 2026, Microsoft presentó este enfoque en la sesión BRK353.
- Enseña el recorrido: SQL y ficheros → Data Factory → lakehouse → agente.
- Di en voz alta qué está en vista previa. Está en [NOVEDADES.md](NOVEDADES.md).

## 3 · Ingesta incremental

1. Abre `sql/05_cambios_en_directo.sql` y ejecútalo: tres reservas nuevas y dos modificadas.
2. Lanza `cj_reservas`. Mientras corre, enseña la columna `modificado_en` en su configuración.
3. Enseña el resultado: **5 filas leídas en `reservas`, no 4.000**.

> «Aquí no hay CDC. Es una fecha de modificación. Es sencillo, pero tiene un precio: si alguien borra una fila, no nos enteramos. Por eso cancelamos y no borramos.»

## 4 · De texto a columnas con IA

1. Abre `df_resenas_directo` y enseña `resenas_origen`: nombres distintos para el mismo pazo, notas de 1 a 5 y de 1 a 10, un teléfono.
2. Pasa a `resenas_ia` y enseña `texto_seguro`.

> «Antes de llamar a la IA, quito los datos de contacto. Lo que no envío no tengo que protegerlo después.»

3. Enseña la columna de AI Prompt y su prompt: valores cerrados y respuesta en JSON.
4. Enseña el resultado de `fn_validar_ia`. Busca `R0497`: nota 5, sentimiento negativo, tema `calefaccion_agua`.

La vista previa puede tardar. Déjala cargada antes de empezar y no la refresques en directo.

## 5 · Orquestación

Abre el **historial** de `pl_luscofusco`. No lo ejecutes: tarda y vuelve a llamar a la IA 600 veces.

## 6 · Preguntas al agente

1. *¿Qué pazo tuvo más quejas entre octubre y diciembre de 2026?* → Pazo do Souto Vello.
2. *¿De qué se quejan? Enséñame tres ejemplos.* → Calefacción y agua caliente.
3. *¿Qué nota media tiene ese pazo en el mismo periodo?* → 3,82.

Abre la consulta que ha generado para la primera respuesta.

> «3,82. El Pazo do Solpor tiene un 3,81. Con la nota son iguales. Con el texto, uno tiene la calefacción rota.»

## 7 · ¿Nos fiamos?

Enseña la tabla de acierto de `02_evaluar_ia`, **con las cifras de tu propia ejecución**.

> «Puedo medirlo porque los datos son sintéticos y sé la respuesta. Con datos reales, etiqueta a mano una muestra y haz lo mismo.»

Antes de producción: procesar solo lo nuevo, vigilar el coste, revisar muestras y no basar un proceso crítico en funciones en vista previa.

## 8 · Cierre

- El dato que avisa puede estar en un texto que nadie lee.
- Limpia y protege antes de llamar a la IA; valida después.
- Todo está en el repositorio.

## Antes de salir

- [ ] Capacidad encendida al menos 30 minutos antes.
- [ ] SQL `05` **sin ejecutar** y Copy job al día.
- [ ] Vista previa del dataflow cargada.
- [ ] Pipeline con una ejecución correcta en el historial.
- [ ] Las tres preguntas del agente probadas hoy.
- [ ] Acierto real de la IA apuntado.
- [ ] Notificaciones apagadas y zoom del navegador al 125 %.
- [ ] Capturas de cada paso guardadas en el portátil.

## Plan B

| Si falla… | Haz esto |
|---|---|
| El Copy job tarda | Enseña la ejecución del ensayo en el historial |
| La IA no responde | Abre `silver.resenas_ia`, ya calculada |
| El agente no responde | Ejecuta la primera consulta de `agente/consultas_ejemplo.sql` en el SQL analytics endpoint |
| No hay red | Capturas del ensayo |
| No tuviste IA en ningún momento | Notebook `99_plan_b`, avisando de que la respuesta es **simulada** |
