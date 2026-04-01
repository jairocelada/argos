from backend.entidades.PuntoPanicoEntity import PuntoPanicoEntity
from backend.database.db import get_connection

class ServicioPuntoPanico():
    
    @staticmethod
    def get_puntos_panico():
        conn = get_connection()
        puntos_panico = []
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = "select * from boton_panico;"
                cursor.execute(sql,)
                resultado = cursor.fetchall()
                for row in resultado:
                    punto_panico = PuntoPanicoEntity(row[0],row[1],row[2],row[3],row[4])
                    puntos_panico.append(punto_panico.to_JSON())
                return puntos_panico
            
        except Exception as err: 
            print(f"Error in listar_modem: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Verificar_serial(serial):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = "select * from boton_panico where serial = %s;"
                cursor.execute(sql,(serial,))
                resultado = cursor.fetchone()
                if(resultado):
                    return True
                else:
                    return False
        except Exception as err:
            print(f"Error in listar_modem: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Inserta_BotonPanico(id_punto,serial,modelo,fecha):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                verificar = ServicioPuntoPanico.Verificar_serial(serial)
                if(verificar):
                    return serial + " este serial ya se encuentra registrado",404
                else:
                    sql = "insert into boton_panico(punto_id,serial,modelo,fecha_inst) values(%s,%s,%s,%s);"
                    cursor.execute(sql,(id_punto,serial,modelo,fecha,))
                    conn.commit()
                    return  serial + " punto panico insertado correctamente",201
                
        except Exception as err:
            
            print(f"Error in insertar: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Eliminar_Boton_panico(serial):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                verificar = ServicioPuntoPanico.Verificar_serial(serial)
                if(verificar):
                    sql = "delete from boton_panico where serial = %s;"
                    cursor.execute(sql,(serial,))
                    conn.commit()
                    return  serial + " Boton panico eliminado correctamente",201
                else:
                    return  serial + " Este boton no se encuentra registrado",400
        except Exception as err:
            print(f"Error in Eliminar: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
            
    @staticmethod
    def Actualizar_Boton_panico(id_punto,serial,modelo,fecha,serial_id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = "update boton_panico set punto_id=%s,serial=%s,modelo=%s,fecha_inst=%s where serial = %s;"
                cursor.execute(sql,(id_punto,serial,modelo,fecha,serial_id))
                conn.commit()
                return  serial + " punto panico actualizado correctamente",201

        except Exception as err:
            print(f"Error in Eliminar: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
    
    @staticmethod
    def Obtener_Serial_id(serial):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                resultado = ServicioPuntoPanico.Verificar_serial(serial)
                if(resultado):
                    sql = "select * from boton_panico where serial = %s;"
                    cursor.execute(sql,(serial,))
                    row = cursor.fetchone()
                    punto_panico = PuntoPanicoEntity(row[0],row[1],row[2],row[3],row[4])
                    punto_panico = punto_panico.to_JSON()
                    return punto_panico
                else:
                    return  serial + " Este boton no se encuentra registrado",400
        except Exception as err:
            print(f"Error in Eliminar: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
        