from backend.entidades.estado_entity import EstadoEntity
from backend.database.db import get_connection

class EstadoService():

    @staticmethod
    def listar_estados():
        estados = []
        conn = get_connection()
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")

        try:
            with conn.cursor() as cursor:
                cursor.execute("SELECT * FROM app_ven911.estados;")
                resultados = cursor.fetchall()
                for fila in resultados:
                    estado = EstadoEntity(fila[0],fila[1])
                    estados.append(estado.to_JSON())
            return estados
        except Exception as ex:
            print(f"Error in listar_estados: {ex}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    @staticmethod
    def Insertar_Estados(nombre):
        conn = get_connection()
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                query = "SELECT * FROM app_ven911.estado;"
                cursor.execute(query)
                resultados = cursor.fetchall()
                for row in resultados:
                    if row[1] == nombre:
                        return nombre + " ya se encuentra",409
                    
                query = "INSERT INTO app_ven911.estado (nombre) VALUES (%s);"
                cursor.execute(query, (nombre,))
                conn.commit()
            return nombre + " Estado insertado correctamente",201           
        except Exception as ex:
            print(f"Error in Insertar_Estados: {ex}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass

    def actualizar_estado(nombre_actual,nombre_actualizar):
        conn = get_connection()
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                query = "SELECT * FROM app_ven911.estado WHERE nombre=%s;"
                cursor.execute(query,(nombre_actual,))
                resultado = cursor.fetchone()
                if resultado:
                    query = "UPDATE app_ven911.estado SET nombre=%s WHERE nombre=%s;"
                    cursor.execute(query, (nombre_actualizar,nombre_actual,))
                    conn.commit()
                    return nombre_actualizar +" Estado actualizado correctamente",200
                else:
                    return nombre_actual + " no se encuentra registrado",404
        except Exception as ex:
            print(f"Error in actualizar_estado: {ex}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass


    def Borrar_estado(nombre):

        conn = get_connection()
        if conn is None:
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                query = "SELECT * FROM app_ven911.estado WHERE nombre=%s;"
                cursor.execute(query,(nombre,))
                resultado = cursor.fetchone()
                if resultado:
                    query = "DELETE FROM estado WHERE nombre=%s;"
                    cursor.execute(query, (nombre,))
                    conn.commit()
                    return nombre +" Estado eliminado correctamente",200
                else:
                    return nombre + " no se encuentra registrado",404
        except Exception as ex:
            print(f"Error in eliminar_estado: {ex}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
