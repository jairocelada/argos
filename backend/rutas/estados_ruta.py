from backend.servicios.estados_servicio import EstadoService
from flask import Blueprint, request, jsonify
import traceback


ruta_estados = Blueprint('ruta_estados', __name__)

@ruta_estados.route('/estados', methods=['GET'])
def obtener_estados():
    try:
        estados = EstadoService.listar_estados()
        return jsonify(estados), 200
        
    except Exception as ex:
        print(f"Error in obtener_estados: {ex}")
        # Imprimir traceback completo para diagnóstico
        print(traceback.format_exc())
        return "error del servidor.", 500
    

@ruta_estados.route('/insertar', methods=['POST'])   
def insertar_estado():
    try:
        data = request.get_json()
        nombre = data['Nombre']
        result = EstadoService.Insertar_Estados(nombre) 
        return result
    except Exception as ex:
        print(f"Error in insertar_estado: {ex}")
        print(traceback.format_exc())
        return "error del servidor.", 500
    

@ruta_estados.route('/actualizar', methods=['PATCH'])  
def actualizar_estado():
    try:
        data = request.get_json()
        nombre = data['Nombre']
        nombre_actualizar = data['Nombre_actualizar']
        result = EstadoService.actualizar_estado(nombre,nombre_actualizar) 
        return result
    except Exception as ex:
        print(f"Error in actualizar_estado: {ex}")
        print(traceback.format_exc())
        return "error del servidor.", 500


@ruta_estados.route('/eliminar', methods=['DELETE'])   
def eliminar_estado():
    try:
        data = request.get_json()
        nombre = data['Nombre']
        result = EstadoService.Borrar_estado(nombre) 
        return result
    except Exception as ex:
        print(f"Error in eliminar_estado: {ex}")
        print(traceback.format_exc())
        return "error del servidor.", 500
