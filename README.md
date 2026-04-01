

## 🛰️ Sistema de Monitoreo VEN911 - Nueva Esparta

## Proyecto: `camera-monitor-system` | Base de Datos: `ven911`

Este repositorio contiene la estructura de base de datos diseñada para ser **independiente del Sistema Operativo** (Agnóstica) mediante el uso del proveedor de localización **ICU**.

------

## 🛠️ Requisitos Previos

- **PostgreSQL 17 o superior** (Recomendado v18.x).
- El servidor debe estar compilado con soporte para **ICU** (estándar en instalaciones oficiales).
- Terminal con acceso a `psql`, `pg_dump`.

------

## 🚀 Guía de Instalación Paso a Paso



## ⚙️ Configuración del Servidor (`postgresql.conf`)

Antes de ejecutar los scripts, localiza el archivo `postgresql.conf` (comúnmente en la carpeta `data` de tu instalación) y asegúrate de modificar los siguientes parámetros para garantizar la compatibilidad y seguridad del sistema:

```ini
# --- CONECTIVIDAD Y RED ---
# Permite que el servidor escuche peticiones de la red local 10.28.x.x
listen_addresses = '*'          

# --- SEGURIDAD ---
# Fuerza el uso del cifrado más seguro para todas las contraseñas
password_encryption = scram-sha-256

# --- LOCALIZACIÓN Y COMPATIBILIDAD ---
# Asegura que el cliente y el servidor hablen el mismo idioma (UTF-8)
client_encoding = utf8
lc_messages = 'es_VE.UTF-8'     # O 'Spanish_Venezuela.1252' en Windows puro

# --- AUDITORÍA (Opcional pero recomendado para VEN911) ---
# Registra cambios en la estructura de las tablas (DDL) en los logs
log_statement = 'ddl'
```

*Nota: Después de modificar este archivo, es necesario **reiniciar el servicio** de PostgreSQL para que los cambios de `listen_addresses` surtan efecto.*

------

## ⚠️ Nota sobre el Reinicio

A diferencia del `pg_hba.conf`, los cambios en `listen_addresses` requieren un **reinicio completo** del servicio:

- **Windows:** `services.msc` -> PostgreSQL -> Reiniciar.
- **Linux:** `sudo systemctl restart postgresql`.

------

## 1. Configuración de Seguridad Local (`pg_hba.conf`)

Para permitir conexiones de red y el uso de `dblink` durante la instalación, localiza tu archivo `pg_hba.conf` y asegúrate de tener:

```text
# Conexión local confiable para el script de inicialización (Temporal)
host    all             all             127.0.0.1/32            trust

# IPs autorizadas de la red VEN911
host    ven911    		ven911    		192.168.x.x/32    		scram-sha-256

```

*Nota: Después de la instalación, cambia `trust` a `scram-sha-256` para máxima seguridad.*

## 2. Automatización de Contraseñas (`pgpass.conf`)

Para evitar que el sistema solicite contraseñas en scripts de mantenimiento o instalaciones:

- **Windows:** `%APPDATA%\postgresql\pgpass.conf`
- **Linux/macOS:** `~/.pgpass` (con permisos `chmod 0600`)

**Contenido:**

```text
localhost:5432:*:postgres:TuClaveAdmin
localhost:5432:ven911:ven911:TuClaveUsuario
```

## 3. Ejecución del Script de Base de Datos

Asegúrate de que tu consola esté en **UTF-8** para evitar errores en acentos (especialmente en Windows CMD):

```batch
:: En Windows CMD
chcp 65001
set PGCLIENTENCODING=utf-8
psql -U postgres -f setup_db.sql
```

------

## 📐 Decisiones de Diseño (Arquitectura)

- **Independencia de SO:** Se utiliza `LOCALE_PROVIDER = 'icu'` y `ICU_LOCALE = 'es-VE'`. Esto permite migrar el Backup entre Windows y Linux sin errores de ordenamiento (*collations*).
- **Esquema Privado:** Todos los objetos residen en `app_ven911`. El esquema `public` ha sido revocado para usuarios externos.
- **Precisión GPS:** Se utiliza `NUMERIC(12, 9)` para coordenadas, garantizando precisión de centímetros en la ubicación de las cámaras.
- **Seguridad:** Autenticación forzada mediante `scram-sha-256`.
- **Monitoreo:** Incluye la vista `vista_monitoreo_puntos` para obtener el estatus consolidado de cada sitio.

------

## 📂 Estructura de Tablas Principales

- `punto_camara`: Información geográfica e IP de conexión de los puntos de monitoreo.
- `camara_hist` / `modem_hist`: Trazabilidad de hardware (Serales, IPs, MACs).
- `ticket_averia`: Gestión de fallas con entes externos (CANTV/Corpoelec).
- `auditoria`: Registro automático de cambios en registros sensibles.

------

## 💾 Mantenimiento y Backups

Se incluye un script `.bat` / `.sh` para realizar respaldos semanales automáticos. El formato de backup es **Custom (`-F c`)**, compatible con cualquier plataforma.

Para que estos scripts funcionen automáticamente sin intervención humana:

1. **Seguridad**: El archivo `pgpass.conf` (Windows) o `.pgpass` (Linux) debe contener la línea de acceso para el usuario `postgres`.
2. **Automatización Windows**: Usa el **Programador de Tareas**, crea una tarea "Semanal", y en la pestaña *Acciones* apunta al archivo `.bat`. Marca la casilla "Ejecutar tanto si el usuario inició sesión como si no".
3. **Automatización Linux**: Usa `crontab -e` y añade:
   `0 3 * * 0 /opt/ven911/scripts/mantenimiento_ven911.sh >> /var/log/postgres_mantenimiento.log 2>&1`
   *(Esto ejecutará el script todos los domingos a las 3:00 AM).*

------

## 📊 Consultas Rápidas
El sistema incluye una vista preconfigurada para el monitoreo de puntos en tiempo real.

```sql
-- Consultar estado general de todos los puntos en Margarita
SELECT * FROM app_ven911.vista_monitoreo_puntos;

-- Filtrar por un municipio específico (ej. Maneiro)
SELECT * FROM app_ven911.vista_monitoreo_puntos WHERE "Municipio" = 'Maneiro';
```

🔒 Seguridad en Git

Este repositorio utiliza un archivo `.gitignore` para evitar la subida de datos sensibles.

- **Nunca** haga commit de archivos `.backup`, `.log` o archivos `pgpass.conf` con claves reales.
- Use los archivos `.example` proporcionados como plantilla para sus configuraciones locales.

------

## 🔄 Procedimiento de Restauración (Disaster Recovery)

En caso de falla del servidor o migración a un nuevo hardware (Windows o Linux), siga estos pasos para restaurar la base de datos desde un archivo `.backup`.

## 1. Preparar el Entorno

Asegúrese de que el usuario `ven911` exista en el nuevo servidor. Si no existe, créelo antes de restaurar:

```sql
CREATE ROLE ven911 WITH LOGIN PASSWORD 'TuClaveSegura';
```

## 2. Crear la Base de Datos "Contenedora"

La base de datos de destino debe crearse con la misma configuración de **independencia de SO (ICU)** que la original:

```sql
CREATE DATABASE ven911 
WITH 
    TEMPLATE = template0 
    OWNER = ven911 
    ENCODING = 'UTF8' 
    LOCALE_PROVIDER = 'icu' 
    ICU_LOCALE = 'es-VE';
```

## 3. Ejecutar la Restauración

Utilice la herramienta `pg_restore`. Al usar el formato **Custom (`-F c`)** en nuestros backups, la restauración es eficiente y permite multihilos:

**En Windows/Linux:**

```batch
:: -d: Base de datos destino | -v: Modo detallado | -j 4: Usa 4 núcleos para mayor velocidad
pg_restore -h localhost -U postgres -d ven911 -v -j 4 "C:\Ruta\A\Tu\archivo.backup"
```

## 4. Verificación Post-Restauración

Una vez finalizado, verifique que los esquemas y permisos se hayan restablecido correctamente:

```sql
psql -U ven911 -d ven911 -c "SELECT count(*) FROM app_ven911.punto_camara;"
```

------

## ⚠️ Notas Importantes para el Administrador

- **Extensiones:** Si su base de datos usaba extensiones adicionales (como `dblink`), asegúrese de que el nuevo servidor tenga las librerías instaladas.
- **Roles:** `pg_restore` no restaura los usuarios del sistema (roles), solo los datos y esquemas. Los roles deben ser creados manualmente o respaldados con `pg_dumpall -g`.
- **Compatibilidad:** Gracias a **ICU**, puede restaurar un backup generado en **Windows** directamente en un servidor **Linux** sin errores de ordenamiento (*collations*).

