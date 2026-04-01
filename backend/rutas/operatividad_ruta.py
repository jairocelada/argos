from backend.servicios.ServicioFunciones import ServicioFuncion
from flask import Blueprint, jsonify, request
from threading import Thread

ruta_operatividad = Blueprint('ruta_operatividad',__name__)

@ruta_operatividad.route('/Operatividad/Conexion',methods=['POST'])
def Verificar_Conexion():
   try:
       data = request.get_json()
       ip = data['ip']
       conexion = ServicioFuncion.verificar_y_registrar_conexion(ip)
       return jsonify(conexion),200
   except Exception as err:
        print(f"Error in Operatividad: {err}")
            
        return "error del servidor.", 500
    
    

def iniciar_hilo_operatividad(socketio):
    ips_a_monitorear = ["172.18.1.8"] # Puedes sacarlas de la DB
    hilo = Thread(target=ServicioFuncion.iniciar_bucle_tiempo_real, args=(socketio, ips_a_monitorear))
    hilo.daemon = True
    hilo.start()

