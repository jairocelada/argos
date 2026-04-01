from backend.servicios.ServicioAuditoria import ServicioAuditoria
from flask import Blueprint, jsonify, request

ruta_auditoria = Blueprint('ruta_auditoria',__name__)

@ruta_auditoria.route('/auditoria/obtener-lista',methods=['GET'])
def Obtener_Lista_auditoria():
    
    try:
        auditoria = ServicioAuditoria.Obtener_Todas_Auditorias()
        return jsonify(auditoria)
    except Exception as err:
        print(f"Error al obtener la Lista De auditoria ${err}")
        return "error del servidor.", 500
    
    
@ruta_auditoria.route('/auditoria/insertar',methods=['POST'])
def Insertar_Regitro_auditoria():
    try:
        data = request.get_json()
        tabla = data['tabla']
        registro_id = data['registro_id']
        campo = data['campo']
        valor_ant = data['valor_ant']
        valor_nuevo = data['valor_nuevo']
        fecha = data['fecha']
        usuario = data['usuario']
        auditoria = ServicioAuditoria.Insertar_Registro_auditoria(tabla,registro_id,campo,valor_ant,valor_nuevo,fecha,usuario)
        return jsonify(auditoria)
    except Exception as err:
        print(f"Error al insertar La auditoria ${err}")
        return "Error del servidor",500
    
    
@ruta_auditoria.route('/auditoria/Eliminar/<registro>',methods=['DELETE'])
def Eliminar_Registro_auditoria(registro):
    try:
        Registro = ServicioAuditoria.Eliminar_Registro_Auditoria(registro)
        return jsonify(Registro),200
    except Exception as err:
        print(f"Error al Eliminar La auditoria ${err}")
        return "Error del servidor",500
    
@ruta_auditoria.route('/auditoria/Actualizar/<registro>',methods=['PATCH'])
def Actualizar_Registro_Auditoria(registro):
    try:
        data = request.get_json()
        tabla = data['tabla']
        campo = data['campo']
        valor_ant = data['valor_ant']
        valor_nuevo = data['valor_nuevo']
        fecha = data['fecha']
        usuario = data['usuario']
        
        Registro = ServicioAuditoria.Actualizar_Registro_Auditoria(tabla,campo,valor_ant,valor_nuevo,fecha,usuario,registro)
        return jsonify(Registro),200
    except Exception as err:
        print(f"Error al actualizar La auditoria ${err}")
        return "Error del servidor",500
