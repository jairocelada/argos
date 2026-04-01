from backend.entidades.ModemEntity import ModemEntity
from backend.database.db import get_connection

class ServicioModem():
    
    @staticmethod
    def Get_modem():
        conn = get_connection()
        Modem = []
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = "select * from modelo_modem;"
                cursor.execute(sql)
                resultado = cursor.fetchall()
                for row in resultado:
                    modem = ModemEntity(row[0],row[1],row[2],row[3])
                    Modem.append(modem.to_JSON())
                return Modem
            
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
    def Verificar_modem_Existente(modelo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = "select * from modelo_modem where modelo = %s;"
                cursor.execute(sql,(modelo,))
                resultado = cursor.fetchone()
                if(resultado):
                    return True
                else:
                    return False
        except Exception as err:    
            print(f"Error in verificar_modem_existente: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
    
    
    @staticmethod
    def Get_Modem_ID(modelo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            bandera = ServicioModem.Verificar_modem_Existente(modelo)
            with conn.cursor() as cursor:
                if(not bandera):
                    return modelo + " Este modelo ya se encuentra registrado",409
                else:
                    sql = "select * from modelo_modem where modelo = %s;"
                    cursor.execute(sql,(modelo,))
                    resultado = cursor.fetchone()
                    modem = ModemEntity(resultado[0],resultado[1],resultado[2],resultado[3])
                    modem = modem.to_JSON()
                    return modem
                
        except Exception as err:
            print(f"error de servidor:{err}")
            conn.rollback()
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
                        
    
    

    @staticmethod
    def Insertar_modem(marca,modelo,tipo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            bandera = ServicioModem.Verificar_modem_Existente(modelo)
            with conn.cursor() as cursor:
                if(bandera):
                    return modelo + " Este modelo ya se encuentra registrado",409
                else:
                    sql = "insert into modelo_modem (marca,modelo,tipo) values (%s,%s,%s);"
                    cursor.execute(sql,(marca,modelo,tipo,))
                    conn.commit()
                    return modelo + " Modem insertado correctamente",201
        except Exception as err:
            print(f"error de servidor:{err}")
            conn.rollback()
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Eliminar_moden(modelo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            bandera  = ServicioModem.Verificar_modem_Existente(modelo)
            with conn.cursor() as cursor:
                if(not bandera):
                    return modelo + " Este modelo no se encuentra registrado",404
                else:
                    sql = "delete from modelo_modem where modelo = %s;"
                    cursor.execute(sql,(modelo,))
                    conn.commit()
                    return modelo + " Modem eliminado correctamente",200
        except Exception as err:
            print(f"error de servidor:{err}")
            conn.rollback()
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Actualizar_modem(marca,modelo,tipo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            bandera = ServicioModem.Verificar_modem_Existente(modelo)
            with conn.curso() as cursor:
                if(not bandera):
                    return modelo + " Este modelo no se encuentra registrado",404
                else:
                    sql = "update modelo_modem set marca = %s, tipo = %s , modelo = %s where modelo = %s;"
                    cursor.execute(sql,(marca,modelo,tipo,modelo,))
                    conn.commit()
                    return modelo + " Modem actualizado correctamente",200
        except Exception as err:
            print(f"error de servidor:{err}")
            conn.rollback()
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
        