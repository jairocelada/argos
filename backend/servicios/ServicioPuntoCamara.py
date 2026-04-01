from backend.entidades.PuntoCamaraEntity import PuntoCamaraEntity
from backend.database.db import get_connection

class ServicioPuntoCamara:

    @staticmethod
    def Obtener_Puntos_camara():
        conn = get_connection()
        Puntos = []

        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'select * from punto_camara;'
                cursor.execute(sql)
                fila = cursor.fetchall()

                for row in fila:
                    punto = PuntoCamaraEntity(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8],row[9],row[10],row[11],row[12],row[13],row[14],row[15],row[16],row[17],row[18],row[19])
                    Puntos.append(punto.to_JSON())
                    return Puntos
        except Exception as err:
            print(f"Error in listar_Puntos_camaras: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass


    @staticmethod
    def Validar_Municipio(nombre):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'select * from municipio where nombre = %s;'
                cursor.execute(sql,(nombre,))
                id = cursor.fetchone()
                
                if(id):
                    id_municipio = id[0]
                    return id_municipio
                else:
                    if(id is None):
                        return None

        except Exception as err:
            print(f"Error in Verificar el municipio: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass


    @staticmethod
    def Validar_Codigo_Punto(codigo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'select * from punto_camara where codigo = %s;'
                cursor.execute(sql,(codigo,))
                verificar = cursor.fetchone()
                if(verificar):
                    return True
                else:
                    return False
        except Exception as err:
            print(f" Error al Intentar la Validacion de punto camara : {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass

    @staticmethod
    def Insertar_Puntos_Camaras(Codigo,Municipio,Direccion,Corrd_lat,Coord_lon,Tlf_rf,Vlan,Serv_id,Dslam_nodo,Puerto,Ip_cpe,Orden_sise,Central,Circuito,Ancho_bd,Vel_mb,Plan,Nro_port,Activo):
        conn = get_connection()

        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'insert into punto_camara(codigo,municipio_id,direccion,coord_lat,coord_lon,tlf_referencia,vlan,serv_id,dslam_nodo,puerto,ip_cpe,orden_sise,central,circuito,ancho_banda,vel_mbps,plan,nro_puertos,activo) values(%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,%s)'
                cursor.execute(sql,(Codigo,Municipio,Direccion,Corrd_lat,Coord_lon,Tlf_rf,Vlan,Serv_id,Dslam_nodo,Puerto,Ip_cpe,Orden_sise,Central,Circuito,Ancho_bd,Vel_mb,Plan,Nro_port,Activo))
                conn.commit()
                return Codigo + " Se ha agragado El nuevo Punto de Camara"
        except Exception as err:
            print(f"Error in Al Insertar el Punto Camara: {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
            
    @staticmethod
    def Eliminar_Punto_Camara(Codigo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'delete from punto_camara where codigo = %s;'
                cursor.execute(sql,(Codigo,))
                conn.commit()
                return Codigo + " Se ha eliminado El punto Camara Correctamente"
        except Exception as err:
            print(f" Error al eliminar El punto camara del lado del servidor : {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass
            
    
    @staticmethod
    def Actualizar_Punto_Camara(Municipio,Direccion,Corrd_lat,Coord_lon,Tlf_rf,Vlan,Serv_id,Dslam_nodo,Puerto,Ip_cpe,Orden_sise,Central,Circuito,Ancho_bd,Vel_mb,Plan,Nro_port,Activo,Codigo):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                verificar = ServicioPuntoCamara.Validar_Codigo_Punto(Codigo)
                if(verificar):
                    sql = 'update punto_camara set municipio_id=%s,direccion=%s,coord_lat=%s,coord_lon=%s,tlf_referencia=%s,vlan=%s,serv_id=%s,dslam_nodo=%s,puerto=%s,ip_cpe=%s,orden_sise=%s,central=%s,circuito=%s,ancho_banda=%s,vel_mbps=%s,plan=%s,nro_puertos=%s,activo=%s where codigo = %s;'
                    cursor.execute(sql,(Municipio,Direccion,Corrd_lat,Coord_lon,Tlf_rf,Vlan,Serv_id,Dslam_nodo,Puerto,Ip_cpe,Orden_sise,Central,Circuito,Ancho_bd,Vel_mb,Plan,Nro_port,Activo,Codigo))
                    conn.commit()
                    return Codigo + " Se ha actualizado el registro de fora correcta"
                else:
                    return Codigo + " Error este Punto no coincide con el codigo de registro"
        except Exception as err:
            print(f" Error al actualizar la informacion del punto camara del lado del servidor : {err}")
            raise
        finally:
            try:
                if(conn):
                    conn.close()
            except Exception:
                pass