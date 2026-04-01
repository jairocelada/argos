from backend.servicios.ServicioPuntoCamara import ServicioPuntoCamara
from flask import Blueprint, request, jsonify


ruta_Punto_camara = Blueprint('ruta_punto_camara',__name__)

@ruta_Punto_camara.route('/Puntos_camara', methods=['GET'])
def Obtener_Puntos_Camaras():
    try:
        Puntos = ServicioPuntoCamara.Obtener_Puntos_camara()
        return jsonify(Puntos),200
    except Exception as err:
        print(f"Error in Puntos Camaras: {err}")
    return "error del servidor.", 500


@ruta_Punto_camara.route('/insertar/Punto-Camara', methods=['POST'])
def Insertar_Punto_Camara():
    try:
        data = request.get_json()
        codigo = data['Codigo']
        Municipio = data['Municipio']
        Direccion = data['Direccion']
        Corrd_lat = data['Corrd_lat']
        Coord_lon = data['Coord_lon']
        Tlf_rf = data['Tlf_rf']
        Vlan = data['Vlan']
        Serv_id = data['Serv_id']
        Dslam_nodo = data['Dslam_nodo']
        Puerto = data['Puerto']
        Ip_cpe = data['Ip_cpe']
        Orden_sise = data['Orden_sise']
        Central = data['Central']
        Circuito = data['Circuito']
        Ancho_bd = data['Ancho_bd']
        Vel_mb = data['Vel_mb']
        Plan = data['Plan']
        Nro_port = data['Nro_port']
        Activo = data['Activo']

        validar  = ServicioPuntoCamara.Validar_Municipio(Municipio)
        print(validar)
        if(validar is not None):
            Punto = ServicioPuntoCamara.Insertar_Puntos_Camaras(codigo,validar,Direccion,Corrd_lat,Coord_lon,Tlf_rf,Vlan,Serv_id,Dslam_nodo,Puerto,Ip_cpe,Orden_sise,Central,Circuito,Ancho_bd,Vel_mb,Plan,Nro_port,Activo)
            return jsonify(Punto),200
        else:
            return jsonify({"error": f"El municipio '{Municipio}' no es válido"}),400
        
    except Exception as err:
        print(f"Error in Puntos Camaras: {err}")
    return "error del servidor.", 500


@ruta_Punto_camara.route('/eliminar/Punto-Camara/<codigo>',methods=['DELETE'])
def Eliminar_Punto_Camara(codigo):
    try:
        Punto = ServicioPuntoCamara.Eliminar_Punto_Camara(codigo)
        return jsonify(Punto),200
    except Exception as err:
        print(f"Error al Eliminar EL punto de la camara del lado cliente : {err}")
        return "error del servidor.", 500
    

@ruta_Punto_camara.route('/actualizar/Punto-Camara/<codigo>', methods=['PATCH'])
def Actualizar_Registro_Punto_Camara(codigo):
    try:
        data = request.get_json()
        Municipio = data['Municipio']
        Direccion = data['Direccion']
        Corrd_lat = data['Corrd_lat']
        Coord_lon = data['Coord_lon']
        Tlf_rf = data['Tlf_rf']
        Vlan = data['Vlan']
        Serv_id = data['Serv_id']
        Dslam_nodo = data['Dslam_nodo']
        Puerto = data['Puerto']
        Ip_cpe = data['Ip_cpe']
        Orden_sise = data['Orden_sise']
        Central = data['Central']
        Circuito = data['Circuito']
        Ancho_bd = data['Ancho_bd']
        Vel_mb = data['Vel_mb']
        Plan = data['Plan']
        Nro_port = data['Nro_port']
        Activo = data['Activo']

        validar  = ServicioPuntoCamara.Validar_Municipio(Municipio)
        print(validar)
        if(validar is not None):
            Punto = ServicioPuntoCamara.Actualizar_Punto_Camara(validar,Direccion,Corrd_lat,Coord_lon,Tlf_rf,Vlan,Serv_id,Dslam_nodo,Puerto,Ip_cpe,Orden_sise,Central,Circuito,Ancho_bd,Vel_mb,Plan,Nro_port,Activo,codigo)
            return jsonify(Punto),200
        else:
            return jsonify({"error": f"El municipio '{Municipio}' no es válido"}),400
        
    except Exception as err:
        print(f"Error in Puntos Camaras: {err}")
    return "error del servidor.", 500
