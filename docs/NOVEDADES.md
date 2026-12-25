# Novedades y estado

Revisado el **25 de diciembre de 2026** con documentación y blogs de Microsoft. Compruébalo otra vez antes de la charla.

La página del vídeo de la sesión BRK353 no se pudo leer al preparar este repositorio. Nada de lo que sigue se atribuye a lo que se dijo en ella.

| Función | Estado | ¿Se usa en la demo? | Fuente |
|---|---|---|---|
| Nueva experiencia de Copilot en Dataflow Gen2 | Vista previa | Opcional | [Novedades de noviembre](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-november-2026-feature-summary/5414311) |
| Columna AI Prompt en Dataflow Gen2 | Anunciada en vista previa; las copias consultadas de la documentación no coinciden. Confírmalo | Sí | [Documentación](https://learn.microsoft.com/fabric/data-factory/dataflow-gen2-ai-functions) |
| Mapping Data Flows en Dataflow Gen2 | Disponibilidad general | No | [Novedades de noviembre](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-november-2026-feature-summary/5414311) |
| Agentes de datos en Microsoft Copilot Chat | Disponibilidad general | Opcional | [Novedades de noviembre](https://community.fabric.microsoft.com/blog/fbc_fabricupdatesblogs/fabric-november-2026-feature-summary/5414311) |
| Copia incremental por columna de fecha en Copy job | La documentación no indica que esté en vista previa | Sí | [Copy job](https://learn.microsoft.com/en-us/fabric/data-factory/what-is-copy-job) |
| CDC en Copy job | No admite SQL database en Fabric como origen | No | [CDC en Copy job](https://learn.microsoft.com/en-us/fabric/data-factory/cdc-copy-job) |
| Historial SCD tipo 2 en Copy job | Las fuentes no coinciden: un artículo externo lo da por general desde septiembre y la documentación consultada decía vista previa | No | [CDC en Copy job](https://learn.microsoft.com/en-us/fabric/data-factory/cdc-copy-job) |

## Para probar el nuevo Copilot

En `df_resenas_directo`, con `resenas_origen` seleccionada:

```text
Explica qué pasos tiene esta consulta y qué problemas de calidad ves en la columna pazo.
```

```text
Crea una consulta que cuente las reseñas por portal y ordénalas de mayor a menor.
```

Pide confirmación antes de sustituir o borrar contenido de una consulta. Léela antes de aceptar.
