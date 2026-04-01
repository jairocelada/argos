from backend.servicios.ServicioPuntoPanico import ServicioPuntoPanico
from flask import Blueprint, jsonify, request

ruta_panico = Blueprint('ruta_panico', __name__)

@ruta_panico.route('/panico',methods = ['GET'])
def Obtener_Botones_panico():
    try:
        panico = ServicioPuntoPanico.get_puntos_panico()
        return jsonify(panico),200
    except Exception as err:
        print(f"Error in boton panico: {err}")
        return "error del servidor.", 500
    
@ruta_panico.route('/insertar/panico', methods = ['POST'])
def Insertat_Boton_panico():
    try:
        data = request.get_json()
        punto = data['punto']
        serial = data['serial']
        modelo = data['modelo']
        fecha = data['fecha']
        panico = ServicioPuntoPanico.Inserta_BotonPanico(punto,serial,modelo,fecha)
        return jsonify(panico),200
    
    except Exception as err:
        print(f"Error al insertar boton panico: {err}")
        return "error del servidor.", 500
    
    
@ruta_panico.route('/eliminar/panico/<serial>',methods = ['DELETE'])
def Eliminar_Boton_panico(serial):
    try:
        panico = ServicioPuntoPanico.Eliminar_Boton_panico(serial)
        return jsonify(panico),200
    except Exception as err:
        print(f"Error in boton panico: {err}")
        return "error del servidor.", 500
    
@ruta_panico.route('/actualizar/panico/<serial>',methods = ['PATCH'])
def Actualizar_Boton_panico(serial):
    try:
        
        resultado = ServicioPuntoPanico.Verificar_serial(serial)
        if(resultado):
            data = request.get_json()
            punto = data['punto']
            serial_aux = data['serial']
            modelo = data['modelo']
            fecha = data['fecha']
            panico = ServicioPuntoPanico.Actualizar_Boton_panico(punto,serial_aux,modelo,fecha,serial)
            return jsonify(panico),200
        else:
            return serial+"el serial ni se encuentra registrado", 400
    except Exception as err:
        print(f"Error in boton panico: {err}")
        return "error del servidor.", 500
    
    
@ruta_panico.route('/id/panico/<serial>', methods = ['GET'])
def Obtener_boton_Serial_id(serial):
    
    try:
        panico = ServicioPuntoPanico.Obtener_Serial_id(serial)
        return jsonify(panico),200
    except Exception as err:
        print(f"Error in boton panico: {err}")
        return "error del servidor.", 500