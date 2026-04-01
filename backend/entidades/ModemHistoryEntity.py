class ModemHistory():
    def __init__(self,id,modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion):
        self.Id = id
        self.ModemId = modem_id
        self.PuntoId = punto_id
        self.Serial = serial
        self.Mac = mac
        self.Modelo = modelo_id
        self.Activo = activo
        self.Valid_from = valid_from
        self.valid_to = valid_to
        self.Motivo = motivo
        self.Descripcion = descripcion
        
    def to_JSON(self):
        return {
            'id': self.Id,
            'Historial': self.ModemId,
            'Punto': self.PuntoId,
            'Serial': self.Serial,
            'Mac': self.Mac,
            'Modelo': self.Modelo,
            'Activo': self.Activo,
            'Valid_form': self.Valid_from,
            'Valid_to': self.valid_to,
            'Motivo': self.Motivo,
            'Descripcion': self.Descripcion
        }