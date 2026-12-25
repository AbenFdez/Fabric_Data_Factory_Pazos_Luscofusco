# Novedades y estado

La sesión trata de las novedades de Fabric Data Factory presentadas en **Microsoft Ignite 2026** (17 a 20 de noviembre). Esta página separa lo nuevo de lo que ya existía, para no presentar como novedad algo anterior.

Revisado el **25 de diciembre de 2026**. Compruébalo otra vez antes de la charla.

## Lo nuevo

Publicado en el resumen de novedades de Fabric de noviembre de 2026, que coincide con Ignite.

| Novedad | Qué aporta | Estado | En la demo |
|---|---|---|---|
| **Nuevo Copilot en Dataflow Gen2** | Buscar datos, crear y cambiar consultas, explicar pasos, revisar fallos y definir destinos conversando. Pide aprobación antes de sustituir o borrar | Vista previa | **Sí, bloque 4** |
| Mapping Data Flows en Dataflow Gen2 | Transformaciones visuales a escala de Spark y reutilización de las de Azure Data Factory y Synapse | Disponibilidad general | Se menciona |
| Destino PostgreSQL en Dataflow Gen2 | Cargar el resultado en una tabla de PostgreSQL | Disponibilidad general | No |
| Google BigQuery y Amazon S3 en Dataflow Gen2 | Escribir en BigQuery y leer o escribir en S3 | Vista previa | No |
| Viva Insights en Copy job | Exportación programada de datos de Viva Insights | Vista previa | No |
| Agentes de datos en Microsoft Copilot Chat | Usar un agente publicado desde el chat. Es de agentes, no de Data Factory | Disponibilidad general | Se menciona |

Fuente de toda la tabla: [Resumen de noviembre](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-november-2026-feature-summary/5414311).

Así se ve **Mapping Data Flow** dentro de Dataflow Gen2. En la demo solo se menciona: no se crea ni se activa *Data flow debug*.

![Editor visual de Mapping Data Flow dentro de Dataflow Gen2](capturas/novedad-mapping-data-flow.png)

Sesión de Ignite sobre el tema: [*AI-ready data integration with Fabric Data Factory* (BRK353)](https://www.youtube.com/watch?v=MbHxAdZqUd0). No se ha podido leer el vídeo al preparar este repositorio, así que puede faltar algo que solo se contara allí.

## Lo que ya existía y completa el flujo

| Función | Estado | Fuente |
|---|---|---|
| Columna AI Prompt en Dataflow Gen2 | Anunciada en vista previa en diciembre de 2025. Confirma su estado actual | [Documentación](https://learn.microsoft.com/fabric/data-factory/dataflow-gen2-ai-functions) |
| Copia incremental por fecha en Copy job | La documentación no indica que esté en vista previa | [Copy job](https://learn.microsoft.com/en-us/fabric/data-factory/what-is-copy-job) |
| CDC en Copy job | No admite SQL database en Fabric como origen, y por eso no se usa | [CDC en Copy job](https://learn.microsoft.com/en-us/fabric/data-factory/cdc-copy-job) |
