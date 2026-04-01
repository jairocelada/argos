from backend.servicios.ServicioModem import ServicioModem
from flask import Blueprint, jsonify, request

ruta_modem = Blueprint('ruta_modem', __name__)

@ruta_modem.route('/modem', methods=['GET'])
def Obtener_modem():
    try:
        modem = ServicioModem.Get_modem()
        return jsonify(modem)
    except Exception as err:
        print(f"Error in modem: {err}")
        return "error del servidor.", 500
    
@ruta_modem.route('/modem/insertar', methods=['POST'])   
def Insertar_modem():
    try:
        marca = request.json['marca']
        modelo = request.json['modelo']
        tipo = request.json['tipo']
        modem = ServicioModem.Insertar_modem(marca,modelo,tipo)
        return jsonify(modem)
    except Exception as err:
        print(f"Error in insertar_modem: {err}")
        return "error del servidor.", 500

@ruta_modem.route('/modem/filter/<modelo>', methods=['GET']) 
def Get_modem_ID(modelo):
    try:
        modem = ServicioModem.Get_Modem_ID(modelo)
        return jsonify(modem)
    except Exception as err:
        print(f"Error in get_modem_ID: {err}")
        return "error del servidor.", 500
    
@ruta_modem.route('/modem/eliminar/<modelo>', methods=['DELETE'])
def Eliminar_modelo(modelo):
    try:
        modem = ServicioModem.Eliminar_moden(modelo)
        return jsonify(modem)
    except Exception as err:
        print(f"Error in eliminar_modelo: {err}")
        return "error del servidor.", 500
    

    
    
