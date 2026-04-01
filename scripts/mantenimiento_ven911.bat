@echo off
setlocal

:: --- CONFIGURACIÓN ---

set USER=postgres
set DB_NAME=ven911
set BACKUP_DIR=C:\Postgres_Mantenimiento\respaldos
set PG_BIN="C:\Program Files\PostgreSQL\18\bin"
set RETENCION_DIAS=7

:: Crear carpeta de respaldos si no existe
if not exist "%BACKUP_DIR%" mkdir "%BACKUP_DIR%"

:: Formato de fecha YYYYMMDD_HHMM para el nombre del archivo
set FECHA=%date:~10,4%%date:~7,2%%date:~4,2%_%time:~0,2%%time:~3,2%
set FECHA=%FECHA: =0%

echo [ %DATE% %TIME% ] Iniciando Respaldo de %DB_NAME%...

:: 1. Optimización previa (Opcional pero recomendado en redes locales)
%PG_BIN%\psql.exe -U %USER% -d %DB_NAME% -c "VACUUM ANALYZE;"

:: 2. Ejecución del Backup (Formato Custom -F c es el más portátil)
%PG_BIN%\pg_dump.exe -U %USER% -F c -b -v -f "%BACKUP_DIR%\backup_%DB_NAME%_%FECHA%.backup" %DB_NAME%

:: 3. Limpieza: Borrar archivos con más de 7 días de antigüedad
forfiles /p "%BACKUP_DIR%" /s /m *.backup /d -%RETENCION_DIAS% /c "cmd /c del @path"

echo [ %DATE% %TIME% ] Mantenimiento finalizado con éxito.
:: pause  <-- Comenta esta línea si lo programas en el Programador de Tareas
