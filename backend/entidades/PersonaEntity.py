class PersonaEntity():
    def __init__(self,id = None,nombre = None, phone = None, estado = None):
        self.Id = id
        self.nombre = nombre
        self.phone = phone
        self.estado = estado
        
    def to__JSON(self):
        return{
            'id': self.Id,
            'Nombre': self.nombre,
            'phone': self.phone,
            'status': self.estado
        }