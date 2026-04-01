from flask import Blueprint, jsonify, request
# Subimos dos niveles para encontrar el servicio desde backend/rutas/Camara_Hist/
from backend.servicios.ServicioCamaraHist import ServicioCamaraHistory

ruta_History_camara = Blueprint('ruta_History_camara',__name__)

@ruta_History_camara.route('/History-Camara/Obtener-Historial',methods=['GET'])
def Get_History():
    try:
        camara = ServicioCamaraHistory.Obtener_Historial_camara()
        return jsonify(camara),200
    except Exception as err:
        print(f"Error in Tickets: {err}")
        
        return "error del servidor.", 500
    
@ruta_History_camara.route('/History-Camara/Obtener-Historial/id/<int:id>',methods=['GET'])
def Obtener_History_ID(id):
    try:
        camara = ServicioCamaraHistory.Obtener_History_ID(id)
        return jsonify(camara),200
    except Exception as err:
        print(f"Error in history: {err}")
        
        return "error del servidor.", 500

@ruta_History_camara.route('/History-Camara/agregar-Historial',methods=['POST'])
def Agregar_History_camara():
    try:
        data = request.get_json()
        camara_id = data['camara_id']
        punto_id = data['punto_id']
        serial = data['serial']
        cam_ip = data['cam_ip']
        modelo_id = data['modelo_id']
        activo = data['activo']
        valid_from = data['valid_from']
        valid_to = data['valid_to']

        camara = ServicioCamaraHistory.Agregar_History_Camara(camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to)
        return jsonify(camara),200
    except Exception as err:
        print(f"Error in Tickets: {err}")
        
        return "error del servidor.", 500


@ruta_History_camara.route('/History-Camara/eliminar-Historial/id/<int:id>',methods=['DELETE'])
def Eliminar_History_camara(id):
    try:
        camara = ServicioCamaraHistory.Eliminar_Registro(id)
        return jsonify(camara),200
    except Exception as err:
        print(f"Error in Tickets: {err}")
        
        return "error del servidor.", 500

    

@ruta_History_camara.route('/History-Camara/Actualizar-Historial/id/<int:id>',methods=['PATCH'])
def Actualizar_History_camara(id):
    try:
        data = request.get_json()
        camara_id = data['camara_id']
        punto_id = data['punto_id']
        serial = data['serial']
        cam_ip = data['cam_ip']
        modelo_id = data['modelo_id']
        activo = data['activo']
        valid_from = data['valid_from']
        valid_to = data['valid_to']

        camara = ServicioCamaraHistory.Actualizar_Registro_History(camara_id,punto_id,serial,cam_ip,modelo_id,activo,valid_from,valid_to,id)
        return jsonify(camara),200
    except Exception as err:
        print(f"Error in Tickets: {err}")
        
        return "error del servidor.", 500
