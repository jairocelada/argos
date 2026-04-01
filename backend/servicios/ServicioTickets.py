from backend.entidades.TicketsEntity import TicketsEntity
from backend.database.db import get_connection

class ServicioTickets:
    
    @staticmethod
    def get_Tickets():
        conn = get_connection()
        Lista = []
        
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'select * from ticket_averia;'
                cursor.execute(sql)
                resultado = cursor.fetchall()
                
                for row in resultado:
                    tickets = TicketsEntity(row[0],row[1],row[2],row[3],row[4],row[5],row[6],row[7],row[8])
                    Lista.append(tickets.to_JSON())
            return Lista
        except Exception as err:
            print(f"Error in listar_Tickets: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Obtener_tickets(id):
        conn = get_connection()
        
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'select * from ticket_averia where id = %s;'
                cursor.execute(sql,(id,))
                resultado = cursor.fetchone()
                if(resultado):
                    data = TicketsEntity(resultado[0],resultado[1],resultado[2],resultado[3],resultado[4],resultado[5],resultado[6],resultado[7],resultado[8])
                    return data.to_JSON()
                else:
                    return "Error el Ticket No fue encontrado",400
        except Exception as err:
            print(f"Error in listar_Tickets: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Insertar_Tickets(punto_id,tipo,ente_comp,num_ticket,fecha_reporte,fecha_cierre,tecnico,estado):
        conn = get_connection()
        
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'INSERT INTO ticket_averia (punto_id, tipo, ente_comp, num_ticket,fecha_reporte,fecha_cierre,responsable_tec, estado) values(%s,%s,%s,%s,%s,%s,%s,%s);'
                cursor.execute(sql,(punto_id,tipo,ente_comp,num_ticket,fecha_reporte,fecha_cierre,tecnico,estado))
                conn.commit()
                return "Se ha agregado el ticket",200
        except Exception as err:
            print(f"Error in Insert_Ticket: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def eliminar_Ticket(id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = 'delete from ticket_averia where id = %s;'
                cursor.execute(sql,(id,))
                conn.commit()
                return "Se ha eliminado Correctamente el Ticket",200
        except Exception as err:
            print(f"Error in Delete_Ticket: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
            
    @staticmethod
    def Actualizar_Ticket(punto_id,tipo,ente_comp,num_ticket,fecha_reporte,fecha_cierre,tecnico,estado,id):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = 'update ticket_averia set punto_id=%s,tipo=%s,ente_comp=%s,num_ticket=%s,fecha_reporte=%s,fecha_cierre=%s,responsable_tec=%s,estado=%s where id = %s;'
                cursor.execute(sql,(punto_id,tipo,ente_comp,num_ticket,fecha_reporte,fecha_cierre,tecnico,estado,id))
                conn.commit()
                return "Se ha actualizado correctamente el ticket",200
        except Exception as err:
            print(f"Error in Delete_Ticket: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
        