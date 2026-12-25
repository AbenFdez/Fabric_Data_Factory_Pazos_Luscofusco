# Pazos Luscofusco · Datos listos para IA con Fabric Data Factory

<p align="center"><img src="assets/logo-pazos-luscofusco.png" alt="Logo de Pazos Luscofusco: un pazo gallego con torre al anochecer" width="320"></p>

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

<table>
  <tr>
    <td align="center" width="33%"><img src="assets/pazos/pazo-do-solpor.jpg" alt="Emblema del Pazo do Solpor" width="250"><br><b>Pazo do Solpor</b><br>Fisterra, A Coruña</td>
    <td align="center" width="33%"><img src="assets/pazos/pazo-da-lua-chea.jpg" alt="Emblema del Pazo da Lúa Chea" width="250"><br><b>Pazo da Lúa Chea</b><br>Cambados, Pontevedra</td>
    <td align="center" width="33%"><img src="assets/pazos/pazo-do-souto-vello.jpg" alt="Emblema del Pazo do Souto Vello" width="250"><br><b>Pazo do Souto Vello</b><br>Folgoso do Courel, Lugo</td>
  </tr>
  <tr>
    <td align="center" width="33%"><img src="assets/pazos/pazo-das-camelias-brancas.jpg" alt="Emblema del Pazo das Camelias Brancas" width="250"><br><b>Pazo das Camelias Brancas</b><br>Vedra, A Coruña</td>
    <td align="center" width="33%"><img src="assets/pazos/pazo-da-ribeira-fonda.jpg" alt="Emblema del Pazo da Ribeira Fonda" width="250"><br><b>Pazo da Ribeira Fonda</b><br>Castro Caldelas, Ourense</td>
    <td align="center" width="33%"><img src="assets/pazos/pazo-do-faro-novo.jpg" alt="Emblema del Pazo do Faro Novo" width="250"><br><b>Pazo do Faro Novo</b><br>Ribadeo, Lugo</td>
  </tr>
</table>

Los concellos son reales; los pazos, no. Todos los datos son sintéticos: clientes, reservas, reseñas y portales son inventados.

## La historia

En otoño de 2026, el **Pazo do Souto Vello** tiene una nota media de **3,82 sobre 5**, casi igual que la del Pazo do Solpor (3,81). Mirando la nota no pasa nada. Pero **21 de sus 28 reseñas contienen una queja**, frente a 5 de 16 en Solpor, y 17 hablan de calefacción o agua caliente.

El dato estaba en el texto. La demo lo convierte en columnas que un informe o un agente pueden consultar.

## Arquitectura

```mermaid
flowchart LR
    SQL[(SQL database<br/>reservas)] -->|Copy job incremental| B[bronze]
    CSV[/CSV de portales<br/>reseñas/] -->|Dataflow Gen2 + AI Prompt| S[silver]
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
| Orquestación | Pipeline `pl_luscofusco` | [Guía, paso 6](docs/GUIA_MONTAJE.md#6--pipeline) |
| Preguntas en lenguaje natural | Agente de datos `Agente_Luscofusco` | [`agente/`](agente) |

## Empieza aquí

1. **[Guía de montaje](docs/GUIA_MONTAJE.md):** paso a paso en Fabric, con las cifras que debes ver.
2. **[Guion de 20 minutos](docs/GUION_20_MIN.md):** qué decir y qué enseñar, con plan B.
3. **[Novedades y estado](docs/NOVEDADES.md):** qué está en vista previa y qué no, con fuentes.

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
└── docs/                         guía, guion y novedades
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
| 32 reseñas con correo y teléfono (ficticios) | `fn_preparar_resenas`, **antes** de llamar a la IA |
| Texto en español, gallego, portugués e inglés | AI Prompt |
| Respuestas de la IA ilegibles o fuera de lista | `fn_validar_ia` |

## Autora

**Alejandra Ben Fernández** · [LinkedIn](https://www.linkedin.com/in/alejandrabenfernandez-data-engineer) · [GitHub](https://github.com/AbenFdez)
