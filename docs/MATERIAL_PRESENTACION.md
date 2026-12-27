# Material para la presentación

Qué contar en cada diapositiva, con qué imagen y de dónde sale cada cifra. El minutado y las frases de la demo están en el [guion](GUION_20_MIN.md); los clics, en la [guía de montaje](GUIA_MONTAJE.md).

## La charla en tres frases

1. Un pazo tiene la misma nota que otro, pero sus huéspedes están pasando frío.
2. Ese aviso estaba en el texto de las reseñas, y ningún informe lo leía.
3. Con Fabric Data Factory, ese texto se limpia, se protege, se clasifica con IA y se comprueba en un mismo flujo.

**Lo que se tienen que llevar:** la IA es un paso del flujo de datos. Lo que la hace fiable es lo que hay antes y después.

## Las cifras que sostienen la historia

Entradas desde el 1 de octubre de 2026.

| Cifra | Qué demuestra | Origen |
|---|---|---|
| **3,82 y 3,81** | Souto Vello y Solpor parecen iguales | Notebook 01, en Fabric |
| **21 de 28** | Tres de cada cuatro reseñas de Souto Vello tienen una queja. En Solpor, 5 de 16 | Notebook 01, en Fabric |
| **17 de 21** | Casi todas hablan de calefacción o agua caliente | Notebook 01, en Fabric |
| **13 de 17** | Se quejaron del frío y aun así pusieron **4 o 5 sobre 5** | Respuesta correcta de los datos |
| **0 de 61** | Quejas de calefacción en Souto Vello antes de octubre: el problema es nuevo | Respuesta correcta de los datos |
| **1 min 33 s** y **2 min 42 s** | Lo que tardó el Dataflow en clasificar 600 reseñas: solo y dentro del pipeline | Ejecuciones en Fabric |
| **4 minutos** | El recorrido completo, de los datos de origen a gold | [Pipeline](capturas/50-pipeline-ejecucion.png), en Fabric |
| **24 → 0** | Reseñas con correo y teléfono (ficticios): 24 en origen, ninguna en el texto que recibe la IA. Mismo resultado en las dos ejecuciones | Datos de origen y [notebook 02](capturas/43-evaluacion-contacto.png), en Fabric |
| **100 %** | Acierto en sentimiento, en las dos ejecuciones | [Notebook 02](capturas/52-evaluacion-segunda.png), en Fabric |
| **99,3 % → 99,7 %** | Acierto en tema: 4 fallos y luego 2 | [1.ª](capturas/45-evaluacion-acierto.png) y [2.ª](capturas/52-evaluacion-segunda.png) ejecución |
| **96,5 % → 97,2 %** | Acierto en idioma: 21 fallos y luego 17. Mismos datos, mismo prompt | [1.ª](capturas/45-evaluacion-acierto.png) y [2.ª](capturas/52-evaluacion-segunda.png) ejecución |
| **0 no válidas** | Todas las respuestas tenían la forma correcta, y aun así había errores | [Notebook 02](capturas/45-evaluacion-acierto.png), en Fabric |

> **La más potente es 13 de 17.** Explica por qué la nota no avisa: la gente es amable, le gusta el pazo, puntúa alto y escribe que pasó frío.

Los datos son sintéticos y el problema de Souto Vello se incluyó a propósito. Dilo en la charla: demuestra cómo funciona el método, no un hallazgo real.

## Diapositiva a diapositiva

### 1 · Portada
- **Título:** Datos listos para IA con Fabric Data Factory
- **Subtítulo:** Novedades de Microsoft Ignite 2026
- **Imagen:** [logo de la cadena](../assets/logo-pazos-luscofusco.png)

### 2 · Quién soy
- Alejandra Ben Fernández, con LinkedIn, GitHub y Medium.

### 3 · «Un 10 sobre 10»
- **En pantalla:** solo la nota, **10/10**, y debajo la reseña `R0497`: *«Un edificio con mucho encanto. El radiador de la habitación estaba helado y nadie lo arregló.»*
- **Qué contar:** enseña primero la nota y espera. Después, el texto. Es el problema completo sin haber dicho una palabra técnica.

### 4 · Seis pazos y un detalle
- **Imagen:** [los seis pazos](../assets/pazos/seis-pazos.jpg)
- **Qué contar:** la historia en 30 segundos, hasta la calefacción que se dejó «un par de inviernos más». No expliques por qué importa: lo descubrirán con el agente.

### 5 · La nota no avisa
- **Gráfico:** barras de los seis pazos. A la izquierda la nota media, a la derecha el número de quejas. Souto Vello, resaltado.
- **Qué contar:** a la izquierda no destaca nadie. A la derecha, uno. Remata con **13 de 17**.

| Pazo | Reseñas | Nota media | Quejas | De calefacción o agua |
|---|---:|---:|---:|---:|
| Pazo do Souto Vello | 28 | 3,82 | 21 | 17 |
| Pazo das Camelias Brancas | 16 | 3,88 | 5 | 0 |
| Pazo do Solpor | 16 | 3,81 | 5 | 0 |
| Pazo da Ribeira Fonda | 16 | 3,94 | 4 | 0 |
| Pazo do Faro Novo | 16 | 4,31 | 3 | 0 |
| Pazo da Lúa Chea | 16 | 4,50 | 1 | 0 |

Souto Vello tiene más reseñas que los demás, así que compara también la proporción: **75 %** con queja, frente al 31 % de Solpor.

### 6 · Qué hay de nuevo en Ignite 2026
- **En pantalla:** tres bloques. **Nuevo Copilot en Dataflow Gen2** (vista previa), **Mapping Data Flows** (disponible) y **más destinos**.
- **Imagen:** [Mapping Data Flow](capturas/novedad-mapping-data-flow.png)
- **Qué contar:** Copy job y AI Prompt ya existían. Distinguirlo da credibilidad. Fuentes en [Novedades](NOVEDADES.md).

- **La prueba:** le pedimos a Copilot que revisara la calidad de los datos y encontró los cuatro problemas. Solo sabía en qué tres columnas mirar. También señaló `R0497`, la reseña de la diapositiva 3 ([captura](capturas/65-copilot-explica-2.png)).

### 7 · El recorrido del dato
- **Gráfico:** bronze → silver → gold → agente, con la pieza de Fabric sobre cada flecha.

| Capa | Qué contiene | Quién la llena |
|---|---|---|
| **bronze** | Lo que llega, sin tocar: reservas y reseñas | Copy job y carga del CSV |
| **silver** | Reseñas limpias y clasificadas; última versión de cada reserva | Dataflow Gen2 y notebook |
| **gold** | Tablas con nombres y descripciones que entiende un agente | Notebook |

### 8 · De una frase a tres columnas
- **En pantalla:** la transformación de una reseña, paso a paso.

| Paso | Resultado |
|---|---|
| Llega | *The manor house is gorgeous. The radiator was freezing and nobody fixed it. Call me on 600 000 000 or write to…* |
| Se protege | *The manor house is gorgeous. The radiator was freezing and nobody fixed it. Call me on [teléfono] or write to [correo]* |
| La IA responde | `{"idioma":"en","sentimiento":"negativo","tema":"calefaccion_agua"}` |
| Se valida | `en` · `negativo` · `calefaccion_agua` · `ia_valida = true` |

- **La frase:** «Lo importante no se lo dejo a la IA». Los correos y teléfonos los quita una regla fija: en las dos ejecuciones, **0** llegaron a la IA. La clasificación varía de una vez a otra; esto no.
- **Qué contar:** son cuatro pasos y la IA es solo uno. Es la reseña `R0508`; la respuesta de la tabla es la correcta. Antes de usarla, comprueba que la IA dijo lo mismo en `silver.resenas_ia`.

### 9 · Demo
- **En pantalla:** una palabra, «Demo», y los cuatro momentos: incremental, Copilot, IA y agente.
- **Capturas de reserva:** [Copy job](capturas/16-copyjob-primera-carga.png), [IA en el editor](capturas/28-dataflow-respuesta-ia.png), [resultado en silver](capturas/39-silver-resenas-ia.png), [resumen de otoño](capturas/41-notebook-gold-otono.png).

### 10 · ¿Nos fiamos?
- **En pantalla:** tres cifras grandes: **97,2 %** idioma, **100 %** sentimiento, **99,7 %** tema. Al lado, en gris, las de la primera ejecución: 96,5 %, 100 % y 99,3 %. Debajo, en pequeño: «600 respuestas válidas. No todas correctas».
- **Capturas:** [primera](capturas/45-evaluacion-acierto.png) y [segunda](capturas/52-evaluacion-segunda.png) ejecución
- **La pregunta para el público:** «¿Qué hemos mejorado entre una y otra?». Respuesta: nada. No se tocó ni el prompt ni los datos.
- **El detalle que lo remata:** `R0153` acertó la primera vez y falló la segunda ([captura](capturas/53-evaluacion-fallos-segunda.png)). La media subió, pero esa reseña empeoró.
- **Ejemplo:** *«O estacionamento fica muito longe»* es portugués, y la IA dijo español. La respuesta era **válida, pero no correcta**.
- **Los cuatro fallos de tema de la primera ejecución** ([captura](capturas/44-evaluacion-fallos.png)) son discutibles incluso para una persona: *«Tudo impecável»*, ¿habla de la limpieza o del trato?
- **Dilo tú antes de que lo pregunten:** es un resultado muy alto, y tiene explicación: las reseñas son sintéticas, cortas y repiten las mismas frases. Con opiniones reales, espera menos acierto y mídelo con una muestra propia.
- **Qué contar:** validar comprueba la forma. Medir comprueba la verdad. Hacen falta las dos.

### 11 · Lo que aprendimos montándolo
- Ver el apartado siguiente. Elige dos: con el fallo del CSV y el de las respuestas cambiantes basta.

### 12 · Antes de llevarlo a producción
- Procesa solo las reseñas nuevas. Cada ejecución completa son unas 600 llamadas.
- Quita los datos personales antes de llamar a la IA.
- Etiqueta a mano una muestra y mide el acierto con ella.
- No bases un proceso crítico en funciones en vista previa.

### 13 · Repositorio
- Código QR a `github.com/AbenFdez/Fabric_Data_Factory_Pazos_Luscofusco`.
- Todo se puede repetir: datos, código y guía con capturas.

### 14 · Gracias
- **Cierre:** «El dato que avisa puede estar en un texto que nadie lee.»

## Lo que aprendimos montándolo

Pasó de verdad al montar esta demo.

**La vista previa no es la ejecución.** El Dataflow leía el CSV del lakehouse y la vista previa era perfecta. Al ejecutarlo, falló: *We cannot convert a value of type Table to type Text* ([captura](capturas/38-dataflow-error-csv.png)). Cargamos el CSV en una tabla de bronze, leímos de ella y funcionó.
*Lección:* no des por bueno un flujo hasta verlo ejecutado.

**Un fallo puede dejar restos.** Aquella ejecución dejó una tabla `silver.resenas_ia` que no se podía abrir. Hubo que borrarla y configurar de nuevo el destino.
*Lección:* después de un error, revisa también el destino.

**La IA no siempre responde lo mismo.** *«Las filloas del desayuno, inolvidables»* salió como gallego la primera vez y como español la segunda, con el mismo prompt.
*Lección:* una prueba suelta no demuestra nada. Hay que medir.

**Al agente hay que hablarle claro.** Le pedimos que avisara cuando el tema o el sentimiento los hubiera puesto una IA. Lo hizo al hablar de temas, pero no al contar quejas, porque la regla no las nombraba.
*Lección:* escribe las reglas con las mismas palabras que usará quien pregunta.

**La capacidad pequeña también cuenta.** Con una F2, el segundo notebook no arrancó porque el primero seguía con la sesión de Spark abierta: error 430 ([captura](capturas/42-notebook-error-430.png)).
*Lección:* cierra las sesiones que no uses, sobre todo antes de una demo.

**Los valores por defecto importan.** El Copy job venía programado cada 15 minutos y el destino apuntaba a `dbo`. La carga del CSV esperaba comas, y el fichero usa punto y coma.
*Lección:* revisa la última pantalla antes de pulsar el botón.

## Los conceptos, en una frase

| Concepto | Cómo explicarlo |
|---|---|
| **Copy job incremental** | Recuerda la última fecha que copió y solo trae lo modificado después |
| **Dataflow Gen2** | Power Query en la nube, con destino en el lakehouse |
| **Copilot en Dataflow Gen2** | Te ayuda a **construir** el flujo mientras lo diseñas |
| **AI Prompt** | Se ejecuta **dentro** del flujo y responde una vez por fila |
| **Validar** | Comprobar que la respuesta tiene la forma esperada |
| **Medir** | Comprobar que la respuesta es verdad |
| **Agente de datos** | Convierte una pregunta en una consulta sobre tablas concretas |

La confusión más habitual será entre Copilot y AI Prompt. Un truco: **Copilot trabaja contigo; AI Prompt trabaja sin ti.**

## Preguntas que te pueden hacer

**¿Cuánto cuesta?**
Consume capacidad de Fabric y aparece como *AI Functions* en la aplicación de métricas. Mira tu propio consumo antes de la charla y no des una cifra de memoria.

**¿Por qué no usar CDC?**
La documentación no incluye SQL database en Fabric como origen de CDC para Copy job. La fecha de modificación funciona, con un límite: no detecta borrados.

**¿Por qué una sola llamada a la IA y no tres?**
Pedimos idioma, sentimiento y tema en un único JSON. Es una llamada por reseña en vez de tres.

**¿Se puede hacer con un notebook?**
Sí. El Dataflow resulta más accesible para quien viene de Power Query. Elige según quién lo vaya a mantener.

**¿Y si alguien escribe una orden dentro de una reseña?**
El prompt indica que la reseña es un dato, no una instrucción, y la respuesta se valida contra listas cerradas. Reduce el riesgo, no lo elimina.

**¿Funciona en gallego?**
Sí, aunque a veces lo confunde con el portugués o el español. El acierto de idioma en el conjunto de los cuatro idiomas fue del 96,5 % y del 97,2 % en dos ejecuciones. No hemos medido el gallego por separado.

## Qué falta para cerrar este material

- [x] Acierto en sentimiento y tema (notebook 02).
- [x] Acierto en idioma (notebook 02).
- [x] Captura del nuevo Copilot respondiendo.
- [ ] Captura de la carga incremental con 5 filas.
- [x] Captura del pipeline en verde.
- [x] Capturas de las tres respuestas del agente.
- [ ] Consumo real de capacidad.
