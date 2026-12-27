# Pazos Luscofusco · Datos listos para IA con Fabric Data Factory

<p align="center"><img src="assets/logo-pazos-luscofusco.png" alt="Logo de Pazos Luscofusco, cadena hotelera de Galicia" width="320"></p>

Datos, código y guía para una sesión sobre las **novedades de Fabric Data Factory que se presentaron en Microsoft Ignite 2026** para integrar datos listos para IA. La demo enseña el nuevo Copilot de Dataflow Gen2 junto con las piezas que completan el flujo: Copy job, AI Prompt, pipelines y agentes de datos.

▶️ **Sesión de Microsoft Ignite 2026:** [AI-ready data integration with Fabric Data Factory (BRK353)](https://www.youtube.com/watch?v=MbHxAdZqUd0)

El detalle de qué es nuevo y qué ya existía está en [Novedades y estado](docs/NOVEDADES.md).

## La empresa

**Pazos Luscofusco** es una cadena hotelera **ficticia** constituida por seis pazos de Galicia:

<p align="center"><img src="assets/pazos/seis-pazos.jpg" alt="Los seis pazos de la cadena con su nombre y concello" width="560"></p>

| Pazo | Concello | Provincia | Zona | Habitaciones |
|---|---|---|---|---:|
| **Pazo do Solpor** | Fisterra | A Coruña | Costa da Morte | 24 |
| **Pazo da Lúa Chea** | Cambados | Pontevedra | Rías Baixas | 30 |
| **Pazo do Souto Vello** | Folgoso do Courel | Lugo | Serra do Courel | 18 |
| **Pazo das Camelias Brancas** | Vedra | A Coruña | Val do Ulla | 22 |
| **Pazo da Ribeira Fonda** | Castro Caldelas | Ourense | Ribeira Sacra | 16 |
| **Pazo do Faro Novo** | Ribadeo | Lugo | A Mariña | 20 |

Todos los datos son sintéticos: clientes, reservas, reseñas y portales son inventados.

## La historia de la cadena

*Luscofusco* es como se llama en gallego al momento en que ya no es de día y todavía no es de noche. Así estaban casi todos estos pazos cuando empezó la historia: a medio apagar.

<table>
  <tr>
    <td align="center" width="230"><img src="assets/pazos/pazo-do-solpor.jpg" alt="Emblema del Pazo do Solpor" width="210"></td>
    <td><b>2011 · Pazo do Solpor</b> (Fisterra)<br><i>El primero</i><br><br>Llevaba más de treinta años cerrado cuando los hermanos <b>Sabela y Martiño Outeiral</b> lo heredaron de su abuela. El viento había arrancado medio tejado y la torre servía de refugio a las gaviotas. Todos les aconsejaron vender. Ellos pidieron un crédito, aprendieron cantería con los vecinos y tardaron tres años en abrir las primeras ocho habitaciones. La primera noche, los huéspedes salieron al acantilado a ver ponerse el sol. De ahí salió el nombre de la cadena.</td>
  </tr>
  <tr>
    <td align="center" width="230"><img src="assets/pazos/pazo-da-lua-chea.jpg" alt="Emblema del Pazo da Lúa Chea" width="210"></td>
    <td><b>2013 · Pazo da Lúa Chea</b> (Cambados)<br><i>El que se unió por convicción</i><br><br>No estaba en ruinas: era la casa de una familia de viticultores que ya no podía mantenerla solo con el vino. Propusieron a los Outeiral un trato sencillo: ellos seguían con las viñas y la cadena se ocupaba de los huéspedes. Hoy es el pazo más grande, y la vendimia se sigue haciendo a mano.</td>
  </tr>
  <tr>
    <td align="center" width="230"><img src="assets/pazos/pazo-das-camelias-brancas.jpg" alt="Emblema del Pazo das Camelias Brancas" width="210"></td>
    <td><b>2015 · Pazo das Camelias Brancas</b> (Vedra)<br><i>El que puso una condición</i><br><br><b>Dona Carme</b>, su última propietaria, cuidó el jardín ella sola durante cuarenta años. Aceptó unirse con una única cláusula: que no se arrancase ninguna camelia. La reforma se dibujó alrededor de los árboles, y por eso el pasillo del ala este hace una curva que ningún arquitecto habría elegido.</td>
  </tr>
  <tr>
    <td align="center" width="230"><img src="assets/pazos/pazo-da-ribeira-fonda.jpg" alt="Emblema del Pazo da Ribeira Fonda" width="210"></td>
    <td><b>2019 · Pazo da Ribeira Fonda</b> (Castro Caldelas)<br><i>El que se había tragado el monte</i><br><br>Abandonado desde los años setenta. Para llegar a la puerta hubo que abrir camino entre las zarzas, y dentro había crecido una higuera en el salón. Se recuperaron primero los bancales de viña, después la capilla y al final la casa. Fueron cuatro años de obra para dieciséis habitaciones.</td>
  </tr>
  <tr>
    <td align="center" width="230"><img src="assets/pazos/pazo-do-faro-novo.jpg" alt="Emblema del Pazo do Faro Novo" width="210"></td>
    <td><b>2021 · Pazo do Faro Novo</b> (Ribadeo)<br><i>El que volvió a encenderse</i><br><br>La casa quedó vacía cuando se marchó el último farero. Durante la reforma apareció su cuaderno, con el tiempo que hizo cada día durante veintidós años. Hoy está en recepción, y la linterna se enciende cada noche a la hora del luscofusco.</td>
  </tr>
  <tr>
    <td align="center" width="230"><img src="assets/pazos/pazo-do-souto-vello.jpg" alt="Emblema del Pazo do Souto Vello" width="210"></td>
    <td><b>2024 · Pazo do Souto Vello</b> (Folgoso do Courel)<br><i>El último y el más difícil</i><br><br>Solo quedaban en pie los muros, la torre y el hórreo. Se rehízo con pizarra y castaño del propio valle, pero el presupuesto se agotó antes de terminar. Hubo que elegir, y se decidió <b>conservar la vieja instalación de calefacción</b> «un par de inviernos más». Recuerda este detalle: volverá a aparecer.</td>
  </tr>
</table>

En trece años, dos hermanos con una casa en ruinas reunieron **seis pazos y 130 habitaciones**. Cada uno llegó con su manera de trabajar: uno apuntaba las reservas en una libreta, otro en una hoja de cálculo y otro en el calendario de la cocina. En **enero de 2025** se estrenó el sistema de reservas común, y ahí empiezan los datos de este repositorio.

> La historia, los pazos y las personas son inventados. Los concellos son reales.

## El problema

Las reservas ya están en un solo sitio. Las opiniones, no: llegan de varios portales, en cuatro idiomas y con notas en escalas distintas. Y nadie tiene tiempo de leerlas todas.

En otoño de 2026, el **Pazo do Souto Vello** tiene una nota media de **3,82 sobre 5**, casi igual que la del Pazo do Solpor (3,81). Mirando la nota no pasa nada. Pero **21 de sus 28 reseñas contienen una queja**, frente a 5 de 16 en Solpor, y 17 hablan de calefacción o agua caliente. Aquel par de inviernos más ha terminado.

El dato estaba en el texto. La demo lo convierte en columnas que un informe o un agente pueden consultar.

## Arquitectura

```mermaid
flowchart LR
    SQL[(SQL database<br/>reservas)] -->|Copy job incremental| B[bronze]
    CSV[/CSV de portales<br/>reseñas/] -->|Load to Tables| B
    B -->|Dataflow Gen2 + AI Prompt| S[silver]
    B -->|Notebook| G[gold]
    S -->|Notebook| G
    G --> A{{Agente de datos}}
    P[[Pipeline]] -.orquesta.-> B
    P -.-> S
    P -.-> G
```

| Pieza | Elemento en Fabric | Material |
|---|---|---|
| Origen operacional | SQL database `sql_luscofusco` | [`sql/`](sql) |
| Ingesta incremental | Copy job `cj_reservas` | [Guía, paso 3](docs/GUIA_MONTAJE.md#3--copy-job-incremental) |
| **Novedad de Ignite:** preparar datos conversando | Nuevo Copilot en Dataflow Gen2 | [Prompts](dataflow/04_prompts_copilot.md) |
| Limpieza y clasificación con IA | Dataflow Gen2 `df_resenas_ia` | [`dataflow/`](dataflow) |
| Modelo para consumo | Lakehouse `lh_luscofusco` y notebooks | [`notebooks/`](notebooks) |
| Orquestación | Pipeline `pl_luscofusco` | [Guía, paso 7](docs/GUIA_MONTAJE.md#7--pipeline) |
| Preguntas en lenguaje natural | Agente de datos `Agente_Luscofusco` | [`agente/`](agente) |

## Empieza aquí

1. **[Guía de montaje](docs/GUIA_MONTAJE.md):** paso a paso en Fabric, con las cifras que debes ver.
2. **[Guion de 20 minutos](docs/GUION_20_MIN.md):** qué decir y qué enseñar, con plan B.
3. **[Material para la presentación](docs/MATERIAL_PRESENTACION.md):** mensaje, imagen y cifras de cada diapositiva, lecciones y preguntas frecuentes.
4. **[Novedades y estado](docs/NOVEDADES.md):** qué está en vista previa y qué no, con fuentes.
5. **[Grabar el vídeo](docs/GRABAR_VIDEO.md):** preparación y escenas para grabar la demo.

¿Solo quieres probarlo sin SQL ni IA? Sube `datos/` al lakehouse y ejecuta `99_plan_b` y después `01_silver_gold`.

## Contenido

```
├── assets/                       logo, icono del área de trabajo e imágenes de los seis pazos
├── generar_datos.py              genera todos los datos (solo Python estándar)
├── datos/
│   ├── operacional/              pazos (6), clientes (900) y reservas (4.000) en CSV
│   ├── resenas/
│   │   ├── resenas_portales.csv  612 filas: 600 reseñas y 12 duplicadas (separador ;)
│   │   ├── resenas_directo.csv   40 reseñas para enseñar la IA en directo
│   │   └── verdad_resenas.csv    respuesta correcta, para medir el acierto de la IA
│   └── plan_b/                   respuesta de IA simulada, con fallos a propósito
├── sql/                          tablas, carga y cambios en directo
├── dataflow/                     funciones de Power Query, prompt de IA y prompts de Copilot
├── notebooks/                    01 silver y gold · 02 evaluar la IA · 99 plan B
├── agente/                       instrucciones y consultas de ejemplo
└── docs/                         guía, guion, material para la presentación y novedades
```

```bash
python generar_datos.py              # semilla 42, resultado reproducible
python generar_datos.py --semilla 7  # otros datos: las cifras de las guías cambian
```

Periodo: entradas del **1 de enero de 2025 al 15 de diciembre de 2026**.

## Problemas de calidad intencionados

| Problema en las reseñas | Dónde se resuelve |
|---|---|
| 12 filas duplicadas | `fn_preparar_resenas` |
| 6 pazos escritos de 24 formas (mayúsculas, minúsculas y espacios) | `fn_preparar_resenas` |
| Notas de 1 a 5 y de 1 a 10 según el portal | `fn_preparar_resenas` |
| 24 reseñas con correo y teléfono (ficticios) | `fn_preparar_resenas`, **antes** de llamar a la IA |
| Texto en español, gallego, portugués e inglés | AI Prompt |
| Respuestas de la IA ilegibles o fuera de lista | `fn_validar_ia` |

## Autora

**Alejandra Ben Fernández** · [LinkedIn](https://www.linkedin.com/in/alejandrabenfernandez-data-engineer) · [GitHub](https://github.com/AbenFdez) · [Medium](https://medium.com/@alejandra.ben78)
