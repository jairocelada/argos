class TicketsEntity:
    def __init__(self,id,punto_id,tipo,ente_comp,num_ticket,fecha_reporte,fecha_cierre,responsable_tec,estado):
        self.Id = id
        self.Punto_id = punto_id
        self.Tipo = tipo
        self.Ente_comp = ente_comp
        self.Num_ticket = num_ticket
        self.Fecha_reporte = fecha_reporte
        self.Fecha_cierre = fecha_cierre
        self.tecnico = responsable_tec
        self.Estado = estado
        
    def to_JSON(self):
        return {
            'id':self.Id,
            'Punto_id': self.Punto_id,
            'Tipo': self.Tipo,
            'Ente_comp' : self.Ente_comp,
            'Num_ticket' : self.Num_ticket,
            'Fecha_reporte': self.Fecha_reporte,
            'Fecha_cierre': self.Fecha_cierre,
            'Tecnico': self.tecnico,
            'Estado' : self.Estado
            
        }