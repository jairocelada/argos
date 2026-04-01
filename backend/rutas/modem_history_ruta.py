from backend.servicios.ServicioModemHistory import ServicioModemHistory
from flask import Blueprint, jsonify, request

ruta_History = Blueprint('ruta_History', __name__)

@ruta_History.route('/Historia-Modem', methods=['GET'])
def Obtener_Historial():

    try:
        Historial = ServicioModemHistory.Get_ModemHistory()
        return jsonify(Historial),200
    except Exception as err:
        print(f"Error in municipios: {err}")
        
        return "error del servidor.", 500
    

@ruta_History.route('/Historia-Modem/insertar', methods=['POST'])
def Insertar_Registro():
    try:
        data = request.get_json()
        modem_id = data['modem_id']
        punto_id = data['punto_id']
        serial = data['serial']
        mac = data['mac']
        modelo_id = data['modelo_id']
        activo = data['activo']
        valid_from = data['valid_from']
        valid_to = data['valid_to']
        motivo = data['motivo']
        descripcion = data['descripcion']
        Historial = ServicioModemHistory.Insert_Data(modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion)
        return jsonify(Historial),200
    except Exception as err:
        print(f"Error in municipios: {err}")
        
        return "error del servidor.", 500
    
@ruta_History.route('/Historia-Modem/Obtener-id/<int:id>', methods=['GET'])
def Obtener_id_History(id):
    try:
        Historial = ServicioModemHistory.Get_id_History(id)
        return jsonify(Historial),200
    except Exception as err:
        print(f"Error in municipios: {err}")
        
        return "error del servidor.", 500
    
@ruta_History.route('/Historia-Modem/eliminar/<int:id>',methods=['DELETE'])
def Eliminar_Elemento(id):
    try:
        historial = ServicioModemHistory.Eliminar_Historial(id)
        return jsonify(historial),200
    except Exception as err:
        print(f"error de Eliminacion : {err}")
        return "Error del servidor",500
    
@ruta_History.route('/Historia-Modem/actualizar',methods=['PATCH'])
def Actualizar_Historial():
    try:
        data = request.get_json()
        id = data['id']
        modem_id = data['modem_id']
        punto_id = data['punto_id']
        serial = data['serial']
        mac = data['mac']
        modelo_id = data['modelo_id']
        activo = data['activo']
        valid_from = data['valid_from']
        valid_to = data['valid_to']
        motivo = data['motivo']
        descripcion = data['descripcion']
        historial = ServicioModemHistory.Actualizar_Historial(modem_id,punto_id,serial,mac,modelo_id,activo,valid_from,valid_to,motivo,descripcion,id)
        return jsonify(historial),200
    except Exception as err:
        print(f"Error al actualizar la informacion:{err}")
        return "error del servidor",500

