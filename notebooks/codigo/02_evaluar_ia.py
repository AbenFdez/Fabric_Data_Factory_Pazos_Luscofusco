# %% [markdown]
# # 02 · ¿Cuánto acierta la IA?
# Los datos son sintéticos, así que conocemos la respuesta correcta de cada reseña. Aquí se compara con lo que ha dicho la IA.
#
# Si `origen_ia` vale `simulada`, los porcentajes **no miden ningún modelo**: son del plan B.
# %%
from pyspark.sql import functions as F

verdad = spark.read.option("header", True).csv("Files/datos/resenas/verdad_resenas.csv")
ia = spark.table("silver.resenas_ia")
cruce = ia.alias("i").join(verdad.alias("v"), "resena_id")
# %%
def acierto(campo):
    return F.round(100 * F.avg(F.when(F.col(f"i.{campo}") == F.col(f"v.{campo}"), 1.0).otherwise(0.0)), 1).alias(f"{campo}_%")

cruce.groupBy("origen_ia").agg(F.count("*").alias("resenas"), *[acierto(c) for c in ["idioma", "sentimiento", "tema"]],
    F.sum(F.when(~F.col("ia_valida"), 1).otherwise(0)).alias("no_validas")).show()
# %% [markdown]
# ## Dónde falla
# Lee estas reseñas antes de cambiar el prompt.
# %%
(cruce.where("NOT (i.tema <=> v.tema) OR NOT (i.sentimiento <=> v.sentimiento)")
    .select("resena_id", "texto_seguro", F.col("i.sentimiento").alias("ia_sentimiento"), F.col("v.sentimiento").alias("real_sentimiento"),
            F.col("i.tema").alias("ia_tema"), F.col("v.tema").alias("real_tema"))
    .orderBy("resena_id").show(20, truncate=80))
# %% [markdown]
# ## ¿Se ha colado algún dato de contacto?
# Debe devolver 0.
# %%
print("Reseñas con correo o teléfono:", ia.where(F.col("texto_seguro").rlike(r"@|\d{3}")).count())
