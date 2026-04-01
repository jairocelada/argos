from backend.entidades.CamaraEntity import CamaraEntity
from backend.database.db import get_connection

class ServicioCamara():
    
    def get_camaras():
        camaras = []
        conn = get_connection()
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = "select * from modelo_camara;"
                cursor.execute(sql)
                resultado = cursor.fetchall()
                for row in resultado:
                    camara = CamaraEntity(row[0],row[1],row[2],row[3])
                    camaras.append(camara.to_JSON())
            return camaras
        
        except Exception as err:
            
            print(f"Error in listar_estados: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
    
    def Inserta_camaras(marca,modelo,tipo):
        conn = get_connection()
        try:
            with conn.cursor() as cursor:
                sql = "select * from modelo_camara where modelo = (%s);"
                cursor.execute(sql,(modelo,))
                resultado = cursor.fetchone()
                if resultado:
                    return modelo + " ya se encuentra",409
                else:
                    sql = "insert into modelo_camara (marca,modelo,tipo) values (%s,%s,%s);"
                    cursor.execute(sql,(marca,modelo,tipo,))
                    conn.commit()
                    return modelo + " Estado insertado correctamente",201
                    
        except Exception as err:
            print(f"Error in listar_estados: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
            
    def Actualizar_camara(marca,modelo,tipo):
        conn = get_connection()
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        
        try:
            with conn.cursor() as cursor:
                sql = "select * from modelo_camara where modelo = (%s);"
                cursor.execute(sql,(modelo,))
                resultado = cursor.fetchone()
                if resultado:
                    sql = "UPDATE modelo_camara SET marca=%s,tipo=%s WHERE modelo=(%s);"
                    cursor.execute(sql,(marca,tipo,modelo,))
                    conn.commit()
                    return marca +" camara actualizado correctamente",200
                else:
                    return marca + " no se encuentra registrado",404
                    
            
        except Exception as err:
            print(f"Error in listar_municipio: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
            
    def Eliminar_camara(modelo):
        conn = get_connection()
        
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql  = "select * from modelo_camara where modelo = (%s);"
                cursor.execute(sql,(modelo,))
                resultado = cursor.fetchone()
                if resultado:
                    sql = "delete from modelo_camara where modelo=%s;"
                    cursor.execute(sql,(modelo,))
                    conn.commit()
                    return modelo +" camara eliminado correctamente",200
                else:
                    return modelo + " no se encuentra registrado",404
        except Exception as err:
            print(f"error de servidor:{err}")
            conn.rollback()
            raise