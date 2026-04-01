class MunicipioEntity:
    """Clase modelo para representar un municipio."""

    def __init__(self, id_municipio=None, nombre=None, id_estado=None):
        self.id_municipio = id_municipio
        self.nombre = nombre
        self.id_estado = id_estado

    def to_JSON(self):
        return {
            'id': self.id_municipio,
            'nombre': self.nombre,
            'id_estado': self.id_estado
        }
