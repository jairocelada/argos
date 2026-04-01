class PuntoPanicoEntity:
    def __init__(self,id=None,idPunto=None,serial=None,modelo=None,fecha=None):
        self.Id = id
        self.IdPunto = idPunto
        self.Serial = serial
        self.Modelo = modelo
        self.Fecha = fecha # Esto será un objeto date o datetime de Python
        
    def to_JSON(self):
        
        # --- A J U S T E S   D E   F E C H A ---
        fecha_serializada = self.Fecha
        
        # 1. Comprobamos si es un objeto de fecha/hora
        if hasattr(self.Fecha, 'isoformat'):
            # 2. Si lo es, usamos isoformat() para obtener el string estándar (YYYY-MM-DD)
            fecha_serializada = self.Fecha.isoformat()
        
        # Si self.Fecha ya es None o un string, se mantiene el valor original.
        
        return {
            'id': self.Id,
            'idPunto': self.IdPunto,
            'serial': self.Serial,
            'modelo': self.Modelo,
            'fecha': fecha_serializada # Usamos el string seguro
        }