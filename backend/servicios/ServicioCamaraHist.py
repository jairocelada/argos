from backend.entidades.CamaraHistEntity import CamaraHistory
from backend.database.db import get_connection


class ServicioCamaraHistory:

    @staticmethod
    def Obtener_Historial_camara():
        conn = get_connection()
        camara = []

        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'select * from camara_hist;'
                cursor.execute(sql)
                result = cursor.fetchall()
                for row in result:
                    Camara = CamaraHistory(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8])
                    camara.append(Camara.to_JSON())
            return camara
        except Exception as err:
            print(f"Error in listar_municipio: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass



    @staticmethod
    def Obtener_History_ID(id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'select * from camara_hist where id = %s;'
                cursor.execute(sql,(id,))
                result = cursor.fetchone()
                if(result):
                    camara = CamaraHistory(result[0],result[1],result[2],result[3],result[4],result[5],result[6],result[7],result[8])
                    return camara.to_JSON()
                    
                else:
                    return str(id) + "No se Encuentra el registro a buscar",400
        except Exception as err:
            print(f"Error in listar_history: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    @staticmethod
    def Agregar_History_Camara(camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'INSERT INTO camara_hist (camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to) VALUES(%s,%s,%s,%s,%s,%s,%s,%s);'
                cursor.execute(sql,(camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to))
                conn.commit()
                return serial + "Se agregado correctamente el historial"
        except Exception as err:
            print(f"Error in listar_municipio: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    @staticmethod
    def Eliminar_Registro(id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'delete from camara_hist where id = %s;'
                cursor.execute(sql,(id,))
                conn.commit()
                return str(id )+" El  registro ha sido eliminado correctamente",200
        except Exception as err:
            print(f"Error in listar_municipio: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    @staticmethod
    def Actualizar_Registro_History(camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to,id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")

        try:
            with conn.cursor() as cursor:
                sql = 'update camara_hist set camara_id=%s,punto_id=%s,serial=%s,cam_ip=%s,modelo_id=%s,activo=%s,valid_from=%s,valid_to=%s where id = %s;'
                cursor.execute(sql,(camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to,id))
                conn.commit()
                return str(id) + "Se ha actualizado el Registro"
        except Exception as err:
            print(f"Error in listar_municipio: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass