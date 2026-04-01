class PuntoCamaraEntity:
    def __init__(self,id,codigo,municipio,direccion,coord_lat,coord_lon,tlf_rf,vlan,serv_id,dslam_nodo,puerto,ip_cpe,orden_sise,central,circuito,ancho_banda,vel_mbps,plan,nro_puertos,activo):
        self.Id = id
        self.Codigo = codigo
        self.Municipio = municipio
        self.Direccion = direccion
        self.Corrd_lat = coord_lat
        self.Coord_lon = coord_lon
        self.Tlf_rf = tlf_rf
        self.Vlan = vlan
        self.Serv_id = serv_id
        self.Dslam_nodo = dslam_nodo
        self.Puerto = puerto
        self.Ip_cpe = ip_cpe
        self.Orden_sise = orden_sise
        self.Central = central
        self.Circuito = circuito
        self.Ancho_bd = ancho_banda
        self.Vel_mb = vel_mbps
        self.Plan = plan
        self.Nro_port = nro_puertos
        self.Activo = activo

       
        
    def to_JSON(self):
        return {
            'id': self.Id,
            'Codigo':self.Codigo,
            'Municipio': self.Municipio,
            'Direccion': self.Direccion,
            'Lactitud': self.Corrd_lat,
            'Longitud': self.Coord_lon,
            'Tlf' : self.Tlf_rf,
            'Vlan': self.Vlan,
            'Servidor': self.Serv_id,
            'Nodo': self.Dslam_nodo,
            'Port': self.Puerto,
            'Ip_cpe': self.Ip_cpe,
            'Orden_sise': self.Orden_sise,
            'Central': self.Central,
            'Circuito': self.Circuito,
            'Ancho_Banda': self.Ancho_bd,
            'Velocidad_Mbps': self.Vel_mb,
            'Plan': self.Plan,
            'Nro_port': self.Nro_port,
            'Status': self.Activo    
        }