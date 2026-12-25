# %% [markdown]
# # 01 · De bronze y silver a gold
# Une las reservas que trae el **Copy job** con las reseñas que clasifica el **Dataflow Gen2**.
#
# Necesita `bronze.pazos`, `bronze.reservas` y `silver.resenas_ia` en el lakehouse predeterminado `lh_luscofusco`.
# %%
spark.sql("CREATE SCHEMA IF NOT EXISTS silver")
spark.sql("CREATE SCHEMA IF NOT EXISTS gold")
# %% [markdown]
# ## Silver · última versión de cada reserva
# El Copy job añade filas a bronze. Una reserva modificada aparece dos veces, y aquí nos quedamos con la más reciente. Si configuras el Copy job en modo *Merge*, este paso da el mismo resultado.
# %%
spark.sql("""
CREATE OR REPLACE TABLE silver.reservas USING DELTA AS
SELECT reserva_id, pazo_id, cliente_id, creada_en, fecha_entrada, fecha_salida,
       noches, huespedes, canal, importe_eur, estado, modificado_en
FROM (
    SELECT *, ROW_NUMBER() OVER (PARTITION BY reserva_id ORDER BY modificado_en DESC) AS orden
    FROM bronze.reservas
)
WHERE orden = 1
""")
# %% [markdown]
# ## Gold · tablas con nombres que un agente entiende
# Los comentarios de tabla y columna documentan el significado para personas y herramientas.
# %%
spark.sql("""
CREATE OR REPLACE TABLE gold.dim_pazo USING DELTA AS
SELECT DISTINCT pazo_id, nombre AS pazo, concello, provincia, habitaciones
FROM bronze.pazos
""")
spark.sql("""
CREATE OR REPLACE TABLE gold.fact_reservas USING DELTA AS
SELECT r.reserva_id, r.pazo_id, p.pazo, r.fecha_entrada,
       CAST(DATE_TRUNC('month', r.fecha_entrada) AS DATE) AS mes_entrada,
       r.noches, r.huespedes, r.canal, r.estado, r.importe_eur,
       CASE WHEN r.estado = 'Completada' THEN r.importe_eur ELSE 0 END AS ingreso_eur
FROM silver.reservas r
JOIN gold.dim_pazo p ON p.pazo_id = r.pazo_id
""")
# %% [markdown]
# Solo pasan a gold las reseñas con una respuesta de IA válida. El resto se queda en silver para revisarlo.
# %%
spark.sql("""
CREATE OR REPLACE TABLE gold.fact_resenas USING DELTA AS
SELECT s.resena_id, s.reserva_id, r.pazo_id, r.pazo, s.fecha AS fecha_resena, r.fecha_entrada, r.mes_entrada,
       s.portal, s.puntuacion_5, s.idioma, s.sentimiento, s.tema,
       CASE WHEN s.sentimiento = 'negativo' THEN 1 ELSE 0 END AS es_queja,
       s.texto_seguro AS texto, s.origen_ia
FROM silver.resenas_ia s
JOIN gold.fact_reservas r ON r.reserva_id = s.reserva_id
WHERE s.ia_valida
""")
# %%
spark.sql("""
CREATE OR REPLACE TABLE gold.resumen_pazo_mes USING DELTA AS
WITH res AS (
    SELECT pazo_id, pazo, mes_entrada, COUNT(*) AS reservas,
           SUM(CASE WHEN estado = 'Cancelada' THEN 1 ELSE 0 END) AS canceladas,
           SUM(ingreso_eur) AS ingresos_eur
    FROM gold.fact_reservas GROUP BY pazo_id, pazo, mes_entrada
), opi AS (
    SELECT pazo_id, mes_entrada, COUNT(*) AS resenas, AVG(puntuacion_5) AS nota_media,
           SUM(es_queja) AS quejas,
           SUM(CASE WHEN tema = 'calefaccion_agua' THEN es_queja ELSE 0 END) AS quejas_calefaccion
    FROM gold.fact_resenas GROUP BY pazo_id, mes_entrada
)
SELECT res.*, COALESCE(opi.resenas, 0) AS resenas, ROUND(opi.nota_media, 2) AS nota_media,
       COALESCE(opi.quejas, 0) AS quejas, COALESCE(opi.quejas_calefaccion, 0) AS quejas_calefaccion
FROM res LEFT JOIN opi ON opi.pazo_id = res.pazo_id AND opi.mes_entrada = res.mes_entrada
""")
# %%
comentarios = {
    "gold.dim_pazo": ("Un registro por hotel (pazo)", {"pazo": "Nombre oficial del hotel"}),
    "gold.fact_reservas": ("Una fila por reserva, en su última versión", {
        "ingreso_eur": "Importe de las reservas completadas; 0 en las confirmadas y canceladas",
        "mes_entrada": "Primer día del mes de la fecha de entrada"}),
    "gold.fact_resenas": ("Una fila por reseña, clasificada con IA", {
        "puntuacion_5": "Nota del huésped de 1 a 5, unificada entre portales",
        "es_queja": "1 si la IA clasifica la reseña como negativa",
        "tema": "Asunto detectado por la IA; calefaccion_agua incluye frío y falta de agua caliente",
        "texto": "Reseña sin correos ni teléfonos"}),
    "gold.resumen_pazo_mes": ("Resumen por pazo y mes de entrada", {}),
}
for tabla, (descripcion, columnas) in comentarios.items():
    spark.sql(f"COMMENT ON TABLE {tabla} IS '{descripcion}'")
    for columna, texto in columnas.items():
        spark.sql(f"ALTER TABLE {tabla} ALTER COLUMN {columna} COMMENT '{texto}'")
# %% [markdown]
# ## Comprobación
# %%
for t in ["bronze.reservas", "silver.reservas", "silver.resenas_ia", "gold.fact_reservas", "gold.fact_resenas"]:
    print(f"{t:<22}{spark.table(t).count():>7}")
# %% [markdown]
# ## La nota no avisa, el texto sí
# Entradas desde el 1 de octubre de 2026.
# %%
otono = spark.sql("""
SELECT pazo, COUNT(*) AS resenas, ROUND(AVG(puntuacion_5), 2) AS nota_media, SUM(es_queja) AS quejas,
       SUM(CASE WHEN tema = 'calefaccion_agua' THEN es_queja ELSE 0 END) AS quejas_calefaccion
FROM gold.fact_resenas
WHERE fecha_entrada >= DATE'2026-10-01'
GROUP BY pazo ORDER BY quejas DESC
""")
otono.show(truncate=False)
