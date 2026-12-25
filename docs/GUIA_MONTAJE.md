# Guía de montaje

Los nombres de menús están en inglés, como en la interfaz de Fabric. Pueden variar un poco, porque varias funciones están en vista previa.

## Qué necesitas

- Una capacidad de Fabric **de pago, F2 o superior**. La IA y el agente [no funcionan en una capacidad de prueba](https://learn.microsoft.com/en-us/training/modules/manage-copilot-fabric/enable-copilot). El resto sí.
- Copilot activado en el tenant y en la capacidad, y una región compatible.
- Permiso para crear elementos en un área de trabajo, por ejemplo `Luscofusco`.

Puedes usar [`assets/workspace-icono.jpg`](../assets/workspace-icono.jpg) como imagen del área de trabajo, en *Workspace settings → General*.

Monta todo **al menos un día antes**. En directo solo se repiten los pasos cortos.

## 1 · Base de datos SQL

1. Crea una **SQL database** llamada `sql_luscofusco`.
2. En el editor de consultas, ejecuta en orden los ficheros `01` a `04` de [`sql/`](../sql). No ejecutes todavía el `05`.
3. Comprueba la carga:

```sql
SELECT COUNT(*) FROM dbo.reservas;   -- 4000
```

## 2 · Lakehouse

1. Crea el lakehouse `lh_luscofusco` con **Lakehouse schemas** marcado.
2. Crea los esquemas `bronze`, `silver` y `gold`.
3. En **Files**, sube la carpeta `datos/` completa. Debe quedar como `Files/datos/...`.

## 3 · Copy job incremental

1. Crea un **Copy job** llamado `cj_reservas`.
2. Origen: `sql_luscofusco`. Tablas: `dbo.pazos`, `dbo.clientes` y `dbo.reservas`.
3. Destino: `lh_luscofusco`, esquema `bronze`, con los nombres `pazos`, `clientes` y `reservas`.
4. Modo: **Incremental copy**. Columna incremental de las tres tablas: `modificado_en`.
5. Método de actualización: **Append**.
6. Ejecútalo una vez. La primera ejecución copia todo: 6, 900 y 4.000 filas.

> **¿Por qué no CDC?** La [tabla de conectores de Microsoft](https://learn.microsoft.com/en-us/fabric/data-factory/cdc-copy-job) no incluye SQL database en Fabric como origen de CDC. Por eso se usa una columna de fecha.
>
> Esto tiene un límite importante: **los borrados no viajan**. En este modelo una reserva no se borra, se marca como `Cancelada`.

## 4 · Dataflow Gen2 con IA

1. Crea un **Dataflow Gen2** llamado `df_resenas_ia`.
2. Crea dos consultas en blanco. En el **Advanced editor** de cada una, pega el código de [`01_fn_preparar_resenas.pq`](../dataflow/01_fn_preparar_resenas.pq) y [`03_fn_validar_ia.pq`](../dataflow/03_fn_validar_ia.pq). Llámalas `fn_preparar_resenas` y `fn_validar_ia`.
3. **Get data → Lakehouse** y elige `Files/datos/resenas/resenas_portales.csv`. Delimitador `;`, codificación UTF-8, primera fila como encabezado. **Elimina el paso de cambio de tipo automático**: la función espera texto. Llama a la consulta `resenas_origen` y desactiva su carga.
4. Nueva consulta en blanco `resenas_ia`, con esta fórmula:

```powerquery
= fn_preparar_resenas(resenas_origen)
```

5. Con `resenas_ia` seleccionada, **Add column → Add AI Prompt column**. Usa el nombre, la columna de contexto y el texto de [`02_prompt_ia.md`](../dataflow/02_prompt_ia.md).
6. Añade un último paso con el botón **fx**. Sustituye el nombre del paso si el tuyo es distinto:

```powerquery
= fn_validar_ia(#"Added AI Prompt")
```

7. Destino de `resenas_ia`: `lh_luscofusco`, esquema `silver`, tabla `resenas_ia`, método **Replace**. Si no ves los esquemas, busca en las opciones avanzadas de la conexión la navegación por jerarquía completa.
8. Publica y ejecuta. Resultado esperado: 600 filas.

Si aparece *Information is required about data privacy*, configura los niveles de privacidad de los orígenes. No los ignores sin revisar qué datos salen.

> **Coste.** Cada ejecución completa hace una llamada por reseña, unas 600, y la vista previa también consume. Aparece como *AI Functions* en la aplicación de métricas de capacidad. En producción, procesa solo las reseñas nuevas.

### Dataflow para el directo

Duplica el dataflow como `df_resenas_directo`, cambia el origen a `resenas_directo.csv` (40 filas) y **quita el destino de datos** para no sobrescribir la tabla buena. En la charla se enseña su vista previa y se usa el nuevo Copilot.

Comprueba que tienes activada la **nueva experiencia de Copilot** (vista previa): hay un interruptor para pasar de la anterior a la nueva. Prueba antes los [prompts](../dataflow/04_prompts_copilot.md) y borra la consulta que crean.

## 5 · Notebooks

Importa los tres notebooks de [`notebooks/`](../notebooks) y añade `lh_luscofusco` como lakehouse predeterminado.

| Notebook | Qué hace |
|---|---|
| `01_silver_gold` | Se queda con la última versión de cada reserva y crea las tablas de gold |
| `02_evaluar_ia` | Compara la IA con la respuesta correcta |
| `99_plan_b` | Carga todo desde CSV con IA simulada. **Sobrescribe bronze y `silver.resenas_ia`** |

Ejecuta `01` y después `02`. **Apunta el acierto real de tu ejecución**: es la cifra que se cuenta en la charla.

## 6 · Pipeline

Crea el pipeline `pl_luscofusco`:

```
Copy job (cj_reservas) ──┐
                         ├─ On success → Notebook (01_silver_gold)
Dataflow (df_resenas_ia) ┘
```

Las dos primeras actividades van en paralelo. Configura uno o dos reintentos en cada una. Ejecútalo completo una vez para tener un historial en verde que enseñar.

## 7 · Agente de datos

1. Crea un **Data agent** llamado `Agente_Luscofusco` y añade `lh_luscofusco`.
2. Marca solo las cuatro tablas de `gold`.
3. Pega las [instrucciones](../agente/instrucciones.md) y las [consultas de ejemplo](../agente/consultas_ejemplo.sql).
4. Haz las tres preguntas de la demo y compara con las cifras de abajo.

## Cifras esperadas

Con la semilla 42, antes de los cambios en directo.

| Tabla | Filas |
|---|---:|
| `bronze.reservas` | 4.000 |
| `silver.reservas` | 4.000 |
| `silver.resenas_ia` | 600 |
| `gold.fact_resenas` | 600, menos las que la IA no responda bien |

Entradas desde el 1 de octubre de 2026. La nota media es exacta. Las quejas son las de la respuesta correcta, así que tu IA puede variar algo:

| Pazo | Reseñas | Nota media | Quejas | De calefacción o agua |
|---|---:|---:|---:|---:|
| **Pazo do Souto Vello** | 28 | 3,82 | **21** | **17** |
| Pazo do Solpor | 16 | 3,81 | 5 | 0 |
| Pazo das Camelias Brancas | 16 | 3,88 | 5 | 0 |
| Pazo da Ribeira Fonda | 16 | 3,94 | 4 | 0 |
| Pazo do Faro Novo | 16 | 4,31 | 3 | 0 |
| Pazo da Lúa Chea | 16 | 4,50 | 1 | 0 |

**Después de ejecutar `05_cambios_en_directo.sql`** y repetir el Copy job y el notebook 01:

| | Antes | Después |
|---|---:|---:|
| Filas que lee el Copy job en `reservas` | 4.000 | **5** |
| `bronze.reservas` | 4.000 | 4.005 |
| `silver.reservas` | 4.000 | 4.003 |

En la primera ejecución del `05`, las reservas 3979 y 3993 bajan 30 €: de 401,56 a 371,56 € y de 343,73 a 313,73 €.

## Volver a empezar

Si has ejecutado el `05` antes de tiempo y el Copy job **todavía no** ha copiado los cambios, basta con ejecutar [`06_deshacer_cambios.sql`](../sql/06_deshacer_cambios.sql).

En los demás casos:

1. Ejecuta de nuevo los SQL `01` a `04`. El `01` borra y vuelve a crear las tablas.
2. Borra `bronze.pazos`, `bronze.clientes` y `bronze.reservas`.
3. Restablece el Copy job a carga completa (*Reset*) o vuelve a crearlo, y ejecútalo.
4. Ejecuta `01_silver_gold`.

## Qué se ha probado y qué no

- **Probado fuera de Fabric:** el generador, los tres notebooks en Spark 3.5 local (con tablas Parquet en lugar de Delta), las consultas del agente y el paso de 4.000 a 4.003 reservas. La sintaxis del código SQL y Power Query se ha validado con un analizador, sin ejecutarla.
- **Pendiente de probar en tu tenant:** el Copy job, los prompts de Copilot, el Dataflow con AI Prompt, el pipeline y el agente.
