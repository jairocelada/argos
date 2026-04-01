from backend.entidades.PersonaEntity import PersonaEntity
from backend.database.db import get_connection

class ServicioPersona():
    
    @staticmethod
    def Get_personas():
        conn = get_connection()
        Personas = []
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        try:
            with conn.cursor() as cursor:
                sql = "select * from personal_tec"
                cursor.execute(sql)
                resultado = cursor.fetchall()
                
                for row in resultado:
                    person = PersonaEntity(row[0],row[1],row[2],row[3])
                    Personas.append(person.to__JSON())
                return Personas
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
    def verificar_Persona(tlf):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try: 
            with conn.cursor() as cursor:
                sql = "select * from personal_tec where phone = %s;"
                cursor.execute(sql,(tlf,))
                resultado = cursor.fetchone()
                if(resultado):
                    return True
                else:
                    return False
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
    def Obtener_Persona_tlf(tlf):
        conn = get_connection()
        
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                verificar = ServicioPersona.verificar_Persona(tlf)
                if(verificar):
                    sql = "select * from personal_tec where phone = %s;"
                    cursor.execute(sql,(tlf,))
                    row = cursor.fetchone()
                    
                    persona = PersonaEntity(row[0],row[1],row[2],row[3])
                    persona = persona.to__JSON()
                    return persona
                else:
                    return tlf + "La persona no se encuentra registrada Verifique el Tlf",400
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
    def Insertar_Personas(nombre,tlf,status):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                verificar = ServicioPersona.verificar_Persona(tlf)
                if(verificar):
                    return tlf + " esta persona ya se encuentra registrado",404
                else:
                    sql = "insert into personal_tec(nombre,phone,activo) values (%s,%s,%s);"
                    cursor.execute(sql,(nombre,tlf,status))
                    conn.commit()
                    return tlf + " esta persona se registrado correctamente",200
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
    def Eliminar_Persona(tlf):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                verificar = ServicioPersona.verificar_Persona(tlf)
                if(verificar):
                    sql = "delete from personal_tec where phone = %s;"
                    cursor.execute(sql,(tlf,))
                    conn.commit()
                    return tlf + "Esta Persona ha sido eliminada correctamente mediante su tlf",200
                else:
                    return tlf + "Esta persona no esta registrada verifique nuevamente el tlf",400
        except Exception as err:
            print(f"Error in eliminar Persona: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
    
    
    
    
    
    
    @staticmethod
    def Actualizar_Persona(nombre,tlf,status,tlf_anterior):
        conn = get_connection()
        if(conn is None):
            raise Exception("No se pudo obtener la conexión a la base de datos.")
        
        try:
            with conn.cursor() as cursor:
                sql = "update personal_tec set nombre=%s,phone=%s,activo=%s where phone = %s;"
                cursor.execute(sql,(nombre,tlf,status,tlf_anterior))
                conn.commit()
                return tlf +  " La persona ha sido actualizada mediante su tlf",200
        except Exception as err:
            print(f"Error in actualizar Persona: {err}")
            raise
        finally:
            try:
                if conn:
                    conn.close()
            except Exception:
                pass
        