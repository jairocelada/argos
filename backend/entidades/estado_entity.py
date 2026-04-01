class EstadoEntity:
    def __init__(self, id_estado=None, nombre=None):
        self.id_estado = id_estado
        self.nombre_estado = nombre


    def to_JSON(self):
        # Usar los atributos definidos en el constructor
        return {
            'id': self.id_estado,
            'nombre': self.nombre_estado
        }