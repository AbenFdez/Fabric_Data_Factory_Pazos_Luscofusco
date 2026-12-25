-- DEMO EN DIRECTO: 3 reservas nuevas y 2 modificadas.
-- El Copy job incremental debe leer 5 filas de reservas, no 4.000.
-- Las tres instrucciones ponen modificado_en: sin esa fecha, el cambio no viaja.
DECLARE @ahora DATETIME = SYSUTCDATETIME();
DECLARE @id INT = (SELECT MAX(reserva_id) FROM dbo.reservas);
DECLARE @dia DATE = DATEADD(DAY, 30, @ahora);

INSERT INTO dbo.reservas
    (reserva_id, pazo_id, cliente_id, creada_en, fecha_entrada, fecha_salida, noches, huespedes, canal, importe_eur, estado, modificado_en)
VALUES
    (@id + 1, 2, 101, @ahora, @dia, DATEADD(DAY, 2, @dia), 2, 2, N'Web propia',       284.00, N'Confirmada', @ahora),
    (@id + 2, 4, 202, @ahora, @dia, DATEADD(DAY, 3, @dia), 3, 2, N'Portal HostelWeb', 405.00, N'Confirmada', @ahora),
    (@id + 3, 1, 303, @ahora, @dia, DATEADD(DAY, 1, @dia), 1, 2, N'Teléfono',         128.00, N'Confirmada', @ahora);

-- Compensación de 30 € a dos huéspedes del Pazo do Souto Vello que pasaron frío
WITH ultimas AS (
    SELECT TOP (2) *
    FROM dbo.reservas
    WHERE pazo_id = 3 AND estado = N'Completada'
    ORDER BY fecha_entrada DESC, reserva_id DESC
)
UPDATE ultimas SET importe_eur = importe_eur - 30, modificado_en = @ahora;

SELECT reserva_id, pazo_id, fecha_entrada, importe_eur, estado, modificado_en
FROM dbo.reservas
WHERE modificado_en = @ahora
ORDER BY reserva_id;
