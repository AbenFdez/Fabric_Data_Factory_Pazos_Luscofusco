-- Deshace 05_cambios_en_directo.sql y deja las 4.000 reservas originales.
-- Úsalo solo si el Copy job todavía NO ha copiado los cambios.
-- Si ya los ha copiado, sigue el apartado "Volver a empezar" de la guía.
DELETE FROM dbo.reservas WHERE reserva_id > 4000;

UPDATE dbo.reservas SET importe_eur = 401.56, modificado_en = '2026-12-13 12:00:00' WHERE reserva_id = 3979;
UPDATE dbo.reservas SET importe_eur = 343.73, modificado_en = '2026-12-12 12:00:00' WHERE reserva_id = 3993;

SELECT COUNT(*) AS reservas, SUM(importe_eur) AS importe_total, MAX(modificado_en) AS ultima_modificacion
FROM dbo.reservas;
