class CamaraHistory():
    def __init__(self,id,camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to):
        self.Id = id
        self.camara_id = camara_id
        self.punto_id = punto_id
        self.serial = serial
        self.cam_ip = cam_ip
        self.modelo_id = modelo_id
        self.activo = activo
        self.valid_from = valid_from
        self.valid_to = valid_to

    def to_JSON(self):
        return {
            'id': self.Id,
            'camara_id': self.camara_id,
            'Punto': self.punto_id,
            'Serial': self.serial,
            'IP': self.cam_ip,
            'modelo_id': self.modelo_id,
            'Activo': self.activo,
            'Valid_from': self.valid_from,
            'Valid_to': self.valid_to,
        }