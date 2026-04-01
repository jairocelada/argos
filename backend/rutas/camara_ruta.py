from backend.servicios.ServicioCamara import ServicioCamara
from flask import Blueprint, request, jsonify

ruta_camara = Blueprint('ruta_camara',__name__)

@ruta_camara.route('/camara', methods=['GET'])
def Obtener_camaras():
    try:
        camaras = ServicioCamara.get_camaras()
        return jsonify(camaras)
    except Exception as err:
        print(f"Error in municipios: {err}")
        return "error del servidor.", 500
    
@ruta_camara.route('/insertar/camara', methods=['POST'])   
def Insertar_camara():
    try:
        data = request.get_json()
        marca = data['marca']
        modelo = data['modelo']
        tipo = data['tipo']
        camara = ServicioCamara.Inserta_camaras(marca,modelo,tipo)
        return jsonify(camara)
    except Exception as err:
        print(f"Error in camara: {err}")
        return "error del servidor.", 500
    
@ruta_camara.route('/actualizar/camara', methods=['PATCH'])  
def actualizar_camara():  
    try:
        data = request.get_json()
        marca = data['marca']
        modelo = data['modelo']
        tipo = data['tipo']
        camara = ServicioCamara.Actualizar_camara(marca,modelo,tipo)
        return jsonify(camara)
    except Exception as err:
        print(f"Error in camara: {err}")
        return "error del servidor.", 500

@ruta_camara.route('/eliminar/camara', methods=['DELETE'])   
def Eliminar_camara():
    try:
        data = request.get_json()
        modelo = data['modelo']
        camara = ServicioCamara.Eliminar_camara(modelo)
        return jsonify(camara)
    except Exception as err:
        print(f"Error in camara: {err}")
        return "error del servidor.", 500
    