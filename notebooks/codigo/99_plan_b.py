# %% [markdown]
# # 99 · Plan B sin SQL ni IA
# Carga las tablas desde los CSV del repositorio y usa una respuesta de IA **simulada**. Sirve para probar el notebook 01 en una capacidad de prueba o para seguir la charla si falla la red.
#
# **Sobrescribe** `bronze.pazos`, `bronze.clientes`, `bronze.reservas` y `silver.resenas_ia`. La simulación no procede de ningún modelo: di en voz alta que es una simulación si la enseñas.
# %%
from pyspark.sql import functions as F

BASE = "Files/datos"
for esquema in ["bronze", "silver", "gold"]:
    spark.sql(f"CREATE SCHEMA IF NOT EXISTS {esquema}")
# %%
esquemas = {
    "pazos": "pazo_id INT, nombre STRING, concello STRING, provincia STRING, habitaciones INT, tarifa_media_eur DECIMAL(9,2), modificado_en TIMESTAMP",
    "clientes": "cliente_id INT, nombre STRING, pais STRING, programa_fidelidad INT, modificado_en TIMESTAMP",
    "reservas": "reserva_id INT, pazo_id INT, cliente_id INT, creada_en TIMESTAMP, fecha_entrada DATE, fecha_salida DATE, noches INT, huespedes INT, canal STRING, importe_eur DECIMAL(9,2), estado STRING, modificado_en TIMESTAMP",
}
for tabla, esquema in esquemas.items():
    (spark.read.option("header", True).option("timestampFormat", "yyyy-MM-dd HH:mm:ss").schema(esquema)
        .csv(f"{BASE}/operacional/{tabla}.csv")
        .write.mode("overwrite").option("overwriteSchema", True).format("delta").saveAsTable(f"bronze.{tabla}"))
# %% [markdown]
# La misma limpieza que hace `fn_preparar_resenas` en el Dataflow, escrita en PySpark.
# %%
crudas = (spark.read.option("header", True).option("sep", ";")
    .option("ignoreLeadingWhiteSpace", False).csv(f"{BASE}/resenas/resenas_portales.csv").dropDuplicates(["resena_id"]))
oficiales = spark.table("bronze.pazos").select(F.col("nombre"), F.lower("nombre").alias("clave"))
simulada = (spark.read.option("header", True).option("escape", '"').csv(f"{BASE}/plan_b/respuesta_ia_simulada.csv")
    .withColumn("ia", F.from_json("respuesta_ia", "idioma STRING, sentimiento STRING, tema STRING")))

resultado = (crudas
    .withColumn("clave", F.lower(F.trim("pazo")))
    .join(oficiales, "clave", "left")
    .join(simulada, "resena_id", "left")
    .withColumn("texto_seguro", F.regexp_replace(F.regexp_replace(F.regexp_replace(F.trim("texto"), r"\s+", " "), r"\S*@\S*", "[correo]"), r"\d{3} \d{3} \d{3}", "[teléfono]"))
    .select("resena_id", F.col("reserva_id").cast("bigint"), F.col("nombre").alias("pazo"), F.to_date("fecha", "dd/MM/yyyy").alias("fecha"), "portal",
            F.when(F.col("portal") == "Portal HostelWeb", F.col("puntuacion").cast("double") / 2).otherwise(F.col("puntuacion").cast("double")).alias("puntuacion_5"),
            "texto_seguro", "ia.idioma", "ia.sentimiento", "ia.tema",
            (F.col("ia.idioma").isNotNull() & F.col("ia.sentimiento").isNotNull() & F.col("ia.tema").isNotNull()).alias("ia_valida"),
            F.lit("simulada").alias("origen_ia")))
resultado.write.mode("overwrite").option("overwriteSchema", True).format("delta").saveAsTable("silver.resenas_ia")
print("Reseñas cargadas:", spark.table("silver.resenas_ia").count())
