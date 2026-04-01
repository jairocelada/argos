class ModemEntity():
    def __init__(self,id=None,marca=None,modelo=None,tipo=None):
        self.Modem_id = id
        self.Marca = marca
        self.Modelo = modelo
        self.Tipo = tipo
        
        
    def to_JSON(self):
        return{
            'Modem_id':self.Modem_id,
            'Marca': self.Marca,
            'Modelo': self.Modelo,
            'Tipo': self.Tipo
        }