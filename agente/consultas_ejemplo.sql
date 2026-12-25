-- Pares pregunta/SQL para el agente de datos. Copia la pregunta y su consulta en "Example queries".

-- ¿Qué pazo tuvo más quejas entre octubre y diciembre de 2026?
SELECT pazo, COUNT(*) AS resenas, SUM(es_queja) AS quejas, AVG(puntuacion_5) AS nota_media
FROM gold.fact_resenas
WHERE fecha_entrada >= '2026-10-01' AND fecha_entrada < '2027-01-01'
GROUP BY pazo
ORDER BY quejas DESC;

-- ¿De qué se quejan los huéspedes del Pazo do Souto Vello desde octubre de 2026?
SELECT tema, COUNT(*) AS quejas
FROM gold.fact_resenas
WHERE pazo = 'Pazo do Souto Vello' AND es_queja = 1 AND fecha_entrada >= '2026-10-01'
GROUP BY tema
ORDER BY quejas DESC;

-- ¿Qué porcentaje de reservas se canceló en cada pazo entre octubre y diciembre de 2026?
SELECT pazo, COUNT(*) AS reservas,
       100.0 * SUM(CASE WHEN estado = 'Cancelada' THEN 1 ELSE 0 END) / COUNT(*) AS porcentaje_canceladas
FROM gold.fact_reservas
WHERE fecha_entrada >= '2026-10-01' AND fecha_entrada < '2027-01-01'
GROUP BY pazo
ORDER BY porcentaje_canceladas DESC;

-- ¿Cuánto ingresó cada pazo en 2026?
SELECT pazo, SUM(ingreso_eur) AS ingresos_eur
FROM gold.fact_reservas
WHERE fecha_entrada >= '2026-01-01' AND fecha_entrada < '2027-01-01'
GROUP BY pazo
ORDER BY ingresos_eur DESC;
