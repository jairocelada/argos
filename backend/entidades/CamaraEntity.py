class CamaraEntity():
    def __init__(self,id=None,marca=None,modelo=None,tipo=None):
        self.Camara_id = id
        self.Marca = marca
        self.Modelo = modelo
        self.Tipo = tipo
        
        
    def to_JSON(self):
        return{
            'Camara_id':self.Camara_id,
            'Marca': self.Marca,
            'Modelo': self.Modelo,
            'Tipo': self.Tipo
        }