from backend.entidades.ModemHistoryEntity import ModemHistory
from backend.database.db import get_connection

class ServicioModemHistory():

    @staticmethod
    def Get_ModemHistory():
        History = []
        conn = get_connection()
        if(conn is None ):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:

                sql = 'select * from modem_hist;'
                cursor.execute(sql)
                result = cursor.fetchall()
                for row in result:
                    Lista_History =  ModemHistory(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],row[10])
                    History.append(Lista_History.to_JSON())
            return History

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
    def Insert_Data(modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion):
        conn  = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'INSERT INTO modem_hist (modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion) VALUES(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s);'
                cursor.execute(sql,(modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion))
                conn.commit()
                return serial + "Se ha registrado correctamente al historial",200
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
    def Get_id_History(id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'select * from modem_hist where id = %s;'
                cursor.execute(sql,(id,))
                result = cursor.fetchone()
                if(result is None):
                    return "No existe ese registro *",400
                else:
                    data = ModemHistory(result[0],result[1],result[2],result[3],result[4],result[5],result[6],result[7],result[8],result[9],result[10])      
            return data.to_JSON()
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
    def Eliminar_Historial(id):
            conn = get_connection()

            if(conn is None):
                raise Exception("No se pudo obtener la conexión a la base de datos.")
            
            try:
                with conn.cursor() as cursor:
                    sql = 'delete from modem_hist where id = %s'
                    cursor.execute(sql,(id,))
                    conn.commit()
                    return "El elemento ha sido eliminado",200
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
    def Actualizar_Historial(modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion,id):
        conn = get_connection()

        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'update modem_hist set modem_id = %s,punto_id = %s,serial = %s,mac = %s,modelo_id = %s,activo=%s,valid_from=%s,valid_to=%s,motivo=%s,descripcion=%s where id = %s;'
                cursor.execute(sql,(modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion,id))
                conn.commit()
                return "Se ha actualizado el elemento correctamente",200
        except Exception as err:
            print(f"Error in listar_municipio: {err}")
            raise
        finally:
                try:
                    if conn:
                        conn.close()
                except Exception:
                    pass

        