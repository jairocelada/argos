/*
SELECT pg_terminate_backend(pid)
FROM pg_stat_activity
WHERE datname = 'ven911'
  AND pid <> pg_backend_pid();

DROP DATABASE ven911;
*/

-- ==========================================================
-- FASE 1: INFRAESTRUCTURA (Ejecutar como superusuario)
-- ==========================================================

-- 1. Crear el usuario con seguridad SCRAM
DO $$ 
BEGIN
    IF NOT EXISTS (SELECT FROM pg_catalog.pg_roles WHERE rolname = 'ven911') THEN
        CREATE ROLE ven911 WITH LOGIN PASSWORD 'TU_CLAVE_AQUI' 
        NOSUPERUSER NOCREATEDB NOCREATEROLE INHERIT NOREPLICATION CONNECTION LIMIT -1;
    END IF;
END $$;

-- 2. Asegurar que dblink esté disponible en la sesión de 'postgres'
CREATE EXTENSION IF NOT EXISTS dblink;

-- 3. Bloque DO para creación condicional de la Base de Datos agnóstica al SO
DO $$
BEGIN
    -- dblink usara pgpass.conf automaticamente para conectar a localhost
    PERFORM dblink_connect('conn_crear_db', 'host=127.0.0.1 user=postgres dbname=postgres');

    IF NOT EXISTS (SELECT FROM pg_database WHERE datname = 'ven911') THEN
        PERFORM dblink_exec('conn_crear_db', 
            'CREATE DATABASE ven911
			 WITH LC_COLLATE = ''Spanish_Venezuela.1252''
			 LC_CTYPE = ''Spanish_Venezuela.1252''
             TEMPLATE = template0 OWNER = ven911 ENCODING = ''UTF8'' 
             LOCALE_PROVIDER = ''icu'' ICU_LOCALE = ''es-VE'' STRATEGY = ''file_copy''');
    END IF;

    PERFORM dblink_disconnect('conn_crear_db');
END $$;


-- 4. Conexión a la base de datos recién verificada/creada
\c ven911

-- 5. [CAMBIO CRÍTICO]: Forzamos que todo lo que cree este script caiga en el esquema privado
-- y no en 'public', para que el usuario ven911 sea el dueño real de su estructura.
CREATE SCHEMA IF NOT EXISTS app_ven911 AUTHORIZATION ven911;
SET search_path TO app_ven911, public;
ALTER ROLE ven911 SET search_path TO app_ven911, public;

-- 6. Quitar permisos automáticos a extraños en el esquema público
REVOKE ALL ON SCHEMA public FROM PUBLIC;
GRANT ALL ON SCHEMA public TO ven911;

-- ==========================================================
-- FASE 2: ESTRUCTURA DE DATOS (Dentro de app_ven911)
-- ==========================================================

-- [SUGERENCIA]: DROP TABLE ahora apunta al esquema correcto para evitar errores
DROP TABLE IF EXISTS ticket_averia CASCADE;
DROP TABLE IF EXISTS modem_hist CASCADE;
DROP TABLE IF EXISTS camara_hist CASCADE;
DROP TABLE IF EXISTS auditoria CASCADE;
DROP TABLE IF EXISTS punto_camara CASCADE;
DROP TABLE IF EXISTS modelo_modem CASCADE;
DROP TABLE IF EXISTS modelo_camara CASCADE;
DROP TABLE IF EXISTS persona CASCADE;
DROP TABLE IF EXISTS parroquias CASCADE;
DROP TABLE IF EXISTS municipios CASCADE;
DROP TABLE IF EXISTS estados CASCADE;

-- 1. CAPA GEOGRÁFICA (Nivel 1)
CREATE TABLE estados (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL UNIQUE
);

-- 2. MUNICIPIOS (Nivel 2)
-- Si borras un estado, se borran sus municipios automáticamente
CREATE TABLE municipios (
    id SERIAL PRIMARY KEY,
    estado_id INTEGER NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    CONSTRAINT municipios_estado_id_fkey 
        FOREIGN KEY (estado_id) 
        REFERENCES estados(id) 
        ON DELETE CASCADE
);

-- 3. PARROQUIAS (Nivel 3)
-- Si borras un municipio, se borran sus parroquias automáticamente
CREATE TABLE parroquias (
    id SERIAL PRIMARY KEY,
    municipio_id INTEGER NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    CONSTRAINT parroquias_municipio_id_fkey 
        FOREIGN KEY (municipio_id) 
        REFERENCES municipios(id) 
        ON DELETE CASCADE
);

-- 2. CAPA DE HARDWARE (MODELOS)
CREATE TABLE modelo_camara (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    tipo VARCHAR(50), 
    descripcion TEXT
);

CREATE TABLE modelo_modem (
    id SERIAL PRIMARY KEY,
    nombre VARCHAR(100) NOT NULL,
    marca VARCHAR(50),
    tecnologia VARCHAR(50) 
);

-- 3. CAPA OPERATIVA
CREATE TABLE persona (
    id SERIAL PRIMARY KEY,
    cedula VARCHAR(20) UNIQUE NOT NULL,
    nombre VARCHAR(100) NOT NULL,
    apellido VARCHAR(100) NOT NULL,
    telefono VARCHAR(20),
    cargo VARCHAR(50) 
);

CREATE TABLE punto_camara (
    id SERIAL PRIMARY KEY,
    codigo_punto VARCHAR(50) UNIQUE NOT NULL, 
    parroquia_id INTEGER REFERENCES parroquias(id),
    direccion_exacta TEXT,
    -- [CAMBIO]: NUMERIC(12,9) ofrece mayor precisión para GPS/GIS que DECIMAL
    latitud NUMERIC(12, 9),
    longitud NUMERIC(12, 9),
    ip_cpe VARCHAR(20),             
    ultima_conexion TIMESTAMP,      
    activo BOOLEAN DEFAULT FALSE,   
    fecha_instalacion DATE DEFAULT CURRENT_DATE
);

-- 4. CAPA DE TRAZABILIDAD
CREATE TABLE camara_hist (
    id SERIAL PRIMARY KEY,
    camara_id INTEGER REFERENCES modelo_camara(id),
    punto_id INTEGER REFERENCES punto_camara(id),
    serial VARCHAR(100) NOT NULL,
    cam_ip VARCHAR(20),
    -- [CAMBIO]: Se eliminó 'modelo_id' redundante ya que camara_id cumple esa función
    activo BOOLEAN DEFAULT TRUE,
    valid_from TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    valid_to TIMESTAMP,
    ultima_conexion TIMESTAMP 
);

CREATE TABLE modem_hist (
    id SERIAL PRIMARY KEY,
    modem_id INTEGER REFERENCES modelo_modem(id),
    punto_id INTEGER REFERENCES punto_camara(id),
    serial VARCHAR(100) NOT NULL,
    mac VARCHAR(17),
    activo BOOLEAN DEFAULT TRUE,
    valid_from TIMESTAMP NOT NULL DEFAULT CURRENT_TIMESTAMP,
    valid_to TIMESTAMP,
    motivo TEXT,
    descripcion TEXT
);

-- 5. INCIDENCIAS Y AUDITORÍA
CREATE TABLE ticket_averia (
    id SERIAL PRIMARY KEY,
    punto_id INTEGER REFERENCES punto_camara(id),
    tipo VARCHAR(100),
    ente_comp VARCHAR(100), 
    num_ticket VARCHAR(50) UNIQUE,
    fecha_reporte TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    fecha_cierre TIMESTAMP,
    responsable_tec VARCHAR(100), 
    estado VARCHAR(20) DEFAULT 'Abierto' CHECK (estado IN ('Abierto', 'Pendiente', 'Cerrado'))
);

CREATE TABLE auditoria (
    id SERIAL PRIMARY KEY,
    tabla VARCHAR(100),
    registro_id VARCHAR(50),
    campo VARCHAR(100),
    valor_ant TEXT,
    valor_nuevo TEXT,
    fecha TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    usuario VARCHAR(100)
);

-- [CAMBIO CRÍTICO]: Asegurar que el usuario ven911 pueda usar las secuencias de los SERIAL
-- para que no de error de "permission denied" al insertar desde la aplicación.
GRANT ALL PRIVILEGES ON ALL TABLES IN SCHEMA app_ven911 TO ven911;
GRANT ALL PRIVILEGES ON ALL SEQUENCES IN SCHEMA app_ven911 TO ven911;

-- ==========================================================
-- 6. DATOS SEMILLA (ISLA DE MARGARITA)
-- ==========================================================
INSERT INTO estados (nombre) VALUES ('Nueva Esparta');
INSERT INTO municipios (estado_id, nombre) VALUES (1, 'Maneiro'), (1, 'Mariño'), (1, 'Antolín del Campo');
INSERT INTO parroquias (municipio_id, nombre) VALUES (1, 'Pampatar'), (2, 'Porlamar'), (3, 'Parroquia Antolín');
INSERT INTO modelo_camara (nombre, tipo) VALUES ('Hikvision PTZ 4MP', 'PTZ'), ('Dahua Bullet 2MP', 'Bullet');
INSERT INTO modelo_modem (nombre, marca, tecnologia) VALUES ('NanoBeam 5AC', 'Ubiquiti', 'Radioenlace'), ('Ont GPON', 'Huawei', 'Fibra');
INSERT INTO punto_camara (codigo_punto, parroquia_id, direccion_exacta, latitud, longitud, ip_cpe, activo) 
VALUES ('V911-MAN-001', 1, 'Entrada Principal Sambil Margarita', 10.992823000, -63.811634000, '192.168.1.50', TRUE);
INSERT INTO camara_hist (camara_id, punto_id, serial, cam_ip, valid_from) 
VALUES (1, 1, 'SN-HIK-998877', '192.168.1.101', CURRENT_TIMESTAMP);

-- ==========================================================
-- FASE 3: VISTAS OPERATIVAS (MONITOREO EN TIEMPO REAL)
-- ==========================================================

CREATE OR REPLACE VIEW vista_monitoreo_puntos AS
SELECT 
    p.codigo_punto AS "ID Punto",
    e.nombre AS "Estado",
    m.nombre AS "Municipio",
    pa.nombre AS "Parroquia",
    p.direccion_exacta AS "Dirección",
    p.ip_cpe AS "IP Antena/Módem",
    CASE 
        WHEN p.activo = TRUE THEN 'CONECTADO' 
        ELSE 'DESCONECTADO' 
    END AS "Estatus Red",
    p.ultima_conexion AS "Sincronizado",
    (SELECT COUNT(*) FROM app_ven911.camara_hist c WHERE c.punto_id = p.id AND c.activo = TRUE) AS "Cámaras Activas"
FROM app_ven911.punto_camara p
JOIN app_ven911.parroquias pa ON p.parroquia_id = pa.id
JOIN app_ven911.municipios m ON pa.municipio_id = m.id
JOIN app_ven911.estados e ON m.estado_id = e.id;

-- Asignar permisos de lectura al usuario ven911 para esta vista
GRANT SELECT ON vista_monitoreo_puntos TO ven911;
