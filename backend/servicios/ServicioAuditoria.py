from backend.entidades.AuditoriaEntity import AuditoriaEntity
from backend.database.db import get_connection

class ServicioAuditoria():
    
    @staticmethod
    def Obtener_Todas_Auditorias():
        conn = get_connection()
        Lista_Auditoria = []
        
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'select * from auditoria;'
                cursor.execute(sql)
                resultado = cursor.fetchall()
                for row in resultado:
                    auditoria = AuditoriaEntity(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7])
                    Lista_Auditoria.append(auditoria.to_JSON())
                    return Lista_Auditoria
        except Exception as err:
            print(f"Error in listar_Personas: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            

    @staticmethod
    def Verificar_Registro(Registro_id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'select * from auditoria where registro_id =%s;'
                cursor.execute(sql,(Registro_id,))
                verificar = cursor.fetchone()
                if(verificar):
                    return True
                else:
                    return False
        except Exception as err:
            print(f"error al hacer la verificacion: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception :
                pass
            
    @staticmethod
    def Insertar_Registro_auditoria(Tabla,Registro_id,Campo,Valor_ant,Valor_Nuevo,Fecha,Usuario):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'insert into auditoria (tabla,registro_id,campo,valor_ant,valor_nuevo,fecha,usuario) values (%s,%s,%s,%s,%s,%s,%s);'
                cursor.execute(sql,(Tabla,Registro_id,Campo,Valor_ant,Valor_Nuevo,Fecha,Usuario,))
                conn.commit()
                return "Registro insertado correctamente",200
        except Exception as err:
            print(f"Error in agregar registro: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Eliminar_Registro_Auditoria(Registro_id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                bandera = ServicioAuditoria.Verificar_Registro(Registro_id)
                if(bandera):
                    sql = 'delete from auditoria where registro_id=%s;'
                    cursor.execute(sql,(Registro_id,))
                    conn.commit()
                    return Registro_id + "EL Registro de auditoria fue eliminado con exito"
                else:
                    return Registro_id + " Este registro no se encuentra registrado"
        except Exception as err:
            print(f"Error in agregar registro: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
            
    @staticmethod
    def Actualizar_Registro_Auditoria(Tabla,Campo,Valor_ant,Valor_Nuevo,Fecha,Usuario,Registro_id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                bandera = ServicioAuditoria.Verificar_Registro(Registro_id)
                if(bandera):
                    sql = 'update auditoria set tabla=%s,campo=%s,valor_ant=%s,valor_nuevo=%s,fecha=%s,usuario=%s where registro_id = %s;'
                    cursor.execute(sql,(Tabla,Campo,Valor_ant,Valor_Nuevo,Fecha,Usuario,Registro_id))
                    conn.commit()
                    return Registro_id + " El Registro Ha sido Actualizado Correctamente"
                else:
                    return Registro_id + " Este Registro No se encuentra registrado"
        except Exception as err:
            print(f"Error al actualizar el Registro del lado servidor : {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass