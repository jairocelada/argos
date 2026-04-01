import time
import subprocess
from backend.database.db import get_connection

class ServicioFuncion():
    
    @staticmethod
    def verificar_y_registrar_conexion(ip, socketio=None):
        """
        Realiza ping, actualiza la base de datos y emite por socket.
        """
        conn = None
        try:
            # 1. ESTABLECER CONEXIÓN
            conn = get_connection()
            ip_limpia = str(ip).strip()
            
            # 2. VERIFICACIÓN DE PING (Específico para Windows: -n 1)
            comando = ["ping", "-n", "1", "-w", "1000", ip_limpia]
            
            try:
                proceso = subprocess.run(
                    comando, 
                    capture_output=True, 
                    text=True, 
                    timeout=3,
                    errors="ignore" 
                )
                
                salida = proceso.stdout.upper()
                # La presencia de "TTL=" confirma que el dispositivo respondió
                responde = "TTL=" in salida
                
                # Debug en consola
                print(f"[PING] {ip_limpia} -> {'ONLINE' if responde else 'OFFLINE'}")
                
            except Exception as e:
                print(f"[ERROR PING]: {e}")
                responde = False

            # 3. REGISTRO EN LA BASE DE DATOS
            with conn.cursor() as cursor:
                # Actualizar Historial de Cámara
                cursor.execute("""
                    UPDATE camara_hist 
                    SET ultima_conexion = CASE WHEN %s THEN NOW() ELSE ultima_conexion END,
                        activo = %s
                    WHERE cam_ip = %s AND valid_to IS NULL;
                """, (responde, responde, ip_limpia))

                # Actualizar Punto/Módem (CPE)
                cursor.execute("""
                    UPDATE punto_camara
                    SET ultima_conexion = CASE WHEN %s THEN NOW() ELSE ultima_conexion END,
                        activo = %s
                    WHERE ip_cpe = %s;
                """, (responde, responde, ip_limpia))
                
                conn.commit()
            
            # 4. PREPARAR RESULTADO
            resultado = {
                "ip": ip_limpia, 
                "online": responde, 
                "timestamp": time.strftime('%H:%M:%S'),
                "status": "procesado exitosamente"
            }

            # 5. EMISIÓN SOCKET.IO (TIEMPO REAL)
            if socketio:
                socketio.emit('cambio_estado', resultado)
                
            return resultado

        except Exception as e:
            if conn: conn.rollback()
            print(f"[ERROR CRÍTICO]: {e}")
            return {"ip": ip, "online": False, "error": str(e)}
        finally:
            if conn:
                conn.close()

    @staticmethod
    def iniciar_bucle_tiempo_real(socketio, lista_ips):
        """
        Mantiene el monitoreo constante. 
        Debe invocarse en un Thread para que el servidor no se detenga.
        """
        print(f">>> Iniciando monitoreo Socket.IO para {len(lista_ips)} IPs...")
        while True:
            for ip in lista_ips:
                # Llamada a la lógica principal
                ServicioFuncion.verificar_y_registrar_conexion(ip, socketio)
            
            # Espera 10 segundos antes de la siguiente vuelta de pings
            time.sleep(10)