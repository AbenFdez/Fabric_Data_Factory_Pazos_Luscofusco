-- Base de datos SQL en Fabric: sql_luscofusco
-- Ejecuta los ficheros 01 a 04 en orden desde el editor de consultas.
DROP TABLE IF EXISTS dbo.reservas;
DROP TABLE IF EXISTS dbo.clientes;
DROP TABLE IF EXISTS dbo.pazos;

CREATE TABLE dbo.pazos (
    pazo_id          INT           NOT NULL PRIMARY KEY,
    nombre           NVARCHAR(80)  NOT NULL,
    concello         NVARCHAR(60)  NOT NULL,
    provincia        NVARCHAR(30)  NOT NULL,
    habitaciones     INT           NOT NULL,
    tarifa_media_eur DECIMAL(9,2)  NOT NULL,
    modificado_en    DATETIME      NOT NULL
);

CREATE TABLE dbo.clientes (
    cliente_id          INT           NOT NULL PRIMARY KEY,
    nombre              NVARCHAR(80)  NOT NULL,
    pais                NVARCHAR(40)  NOT NULL,
    programa_fidelidad  BIT           NOT NULL,
    modificado_en       DATETIME      NOT NULL
);

CREATE TABLE dbo.reservas (
    reserva_id     INT           NOT NULL PRIMARY KEY,
    pazo_id        INT           NOT NULL REFERENCES dbo.pazos (pazo_id),
    cliente_id     INT           NOT NULL REFERENCES dbo.clientes (cliente_id),
    creada_en      DATETIME      NOT NULL,
    fecha_entrada  DATE          NOT NULL,
    fecha_salida   DATE          NOT NULL,
    noches         INT           NOT NULL,
    huespedes      INT           NOT NULL,
    canal          NVARCHAR(40)  NOT NULL,
    importe_eur    DECIMAL(9,2)  NOT NULL,
    estado         NVARCHAR(20)  NOT NULL,   -- Confirmada, Completada o Cancelada
    modificado_en  DATETIME      NOT NULL    -- marca de agua del Copy job
);

CREATE INDEX ix_reservas_modificado ON dbo.reservas (modificado_en);
