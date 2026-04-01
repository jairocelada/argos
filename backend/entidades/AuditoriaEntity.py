class AuditoriaEntity():
    
    def __init__(self,id,tabla,registro_id,campo,valor_ant,valor_nuevo,fecha,usuario):
        self.Id = id
        self.Tabla = tabla
        self.Registro_id = registro_id
        self.Campo = campo
        self.Valor_ant = valor_ant
        self.Valor_Nuevo = valor_nuevo
        self.Fecha = fecha
        self.Usuario = usuario
        
    def to_JSON(self):
        return{
            "Id": self.Id,
            "Tabla": self.Tabla,
            "Registro": self.Registro_id,
            "Campo": self.Campo,
            "Valor Anterior": self.Valor_ant,
            "Valor Nuevo": self.Valor_Nuevo,
            "Fecha": self.Fecha,
            "Usuario": self.Usuario
        }