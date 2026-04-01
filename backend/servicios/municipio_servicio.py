from backend.entidades.municipio_entity import MunicipioEntity
from backend.database.db import db_session
from backend.config import DB_SCHEMA 


class MunicipioServicio:

    @staticmethod
    def get_municipios():
        try:
            with db_session() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(f"SELECT id, nombre, estado_id "
                                   f"FROM {DB_SCHEMA}.municipios;")
                    res = cursor.fetchall()
                    return [MunicipioEntity(r[0], r[1], r[2]).to_JSON() 
                            for r in res], 200
        except Exception as err:
            return f"Error: {str(err)}", 500

    @staticmethod
    def get_municipio(id_municipio):
        try:
            with db_session() as conn:
                with conn.cursor() as cursor:
                    cursor.execute(f"SELECT id, nombre, estado_id FROM "
                                   f"{DB_SCHEMA}.municipios WHERE id = %s;", (id_municipio,))
                    r = cursor.fetchone()
                    if r:
                        return MunicipioEntity(r[0], r[1], r[2]).to_JSON(), 200

                    return "No encontrado", 404
        except Exception as err:
            return f"Error: {str(err)}", 500

    @staticmethod
    def create_municipio(nombre, id_estado):
        try:
            with db_session() as conn:
                with conn.cursor() as cursor:
                    # 1. Validar si el estado existe
                    cursor.execute(f"SELECT id FROM {DB_SCHEMA}.estados "
                                   f"WHERE id=%s;", (id_estado,))
                    if not cursor.fetchone():
                        return f'Estado "{id_estado}" no existe', 404
                    
                    # 2. Validar duplicidad inteligente (Ej: 'Mariño' vs 'Santiago Mariño')
                    # Buscamos si el nombre nuevo está contenido en uno existente 
                    # o viceversa dentro del mismo estado.
                    sql_dup = (f"SELECT nombre FROM {DB_SCHEMA}.municipios "
                               f"WHERE (nombre ILIKE %s OR %s ILIKE "
                               f"CONCAT('%%', nombre, '%%')) "
                               f"AND estado_id = %s;")
                    
                    # Buscamos coincidencias parciales
                    busqueda = f"%{nombre}%"
                    cursor.execute(sql_dup, (busqueda, nombre, id_estado))
                    existe = cursor.fetchone()
                    
                    if existe:
                        return (f'Ya existe un municipio similar ("{existe[0]}") '
                                f'en este estado.'), 400

                    # 3. Insertar si todo es correcto
                    cursor.execute(f"INSERT INTO {DB_SCHEMA}.municipios "
                                   f"(nombre, estado_id) VALUES (%s, %s);", 
                                   (nombre, id_estado))
                    conn.commit()
                    return f'Municipio "{nombre}" creado exitosamente', 201
        except Exception as err:
            return f"Error en creación: {str(err)}", 500

    @staticmethod
    def update_municipio(id_municipio, nuevo_nombre, id_estado):
        try:
            with db_session() as conn:
                with conn.cursor() as cursor:
                    # 1. Validar existencia del municipio a editar
                    cursor.execute(f"SELECT id FROM {DB_SCHEMA}.municipios "
                                   f"WHERE id = %s;", (id_municipio,))
                    if not cursor.fetchone():
                        return f'ID "{id_municipio}" no existe', 404

                    # 2. Validar que el estado destino exista
                    cursor.execute(f"SELECT id FROM {DB_SCHEMA}.estados "
                                   f"WHERE id = %s;", (id_estado,))
                    if not cursor.fetchone():
                        return f'Estado "{id_estado}" no existe', 404

                    # 3. Proceder con la actualización
                    sql = (f"UPDATE {DB_SCHEMA}.municipios SET nombre=%s, "
                           f"estado_id=%s WHERE id=%s;")
                    cursor.execute(sql, (nuevo_nombre, id_estado, id_municipio))
                    conn.commit()
                    return f'Municipio "{nuevo_nombre}" actualizado', 200
        except Exception as err:
            return f"Error en actualización: {str(err)}", 500

    @staticmethod
    def delete_municipio(id_municipio):
        try:
            with db_session() as conn:
                with conn.cursor() as cursor:
                    # 1. Validar existencia antes de borrar
                    cursor.execute(f"SELECT nombre FROM {DB_SCHEMA}.municipios "
                                   f"WHERE id = %s;", (id_municipio,))
                    row = cursor.fetchone()
                    if not row:
                        return f'No se puede eliminar: ID "{id_municipio}" no existe', 404

                    # 2. Proceder con el borrado
                    cursor.execute(f"DELETE FROM {DB_SCHEMA}.municipios "
                                   f"WHERE id = %s;", (id_municipio,))
                    conn.commit()
                    return f'Municipio "{row[0]}" eliminado correctamente', 200
        except Exception as err:
            return f"Error al eliminar: {str(err)}", 500
