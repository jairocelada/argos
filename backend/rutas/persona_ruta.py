from backend.servicios.ServicioPersona import ServicioPersona
from flask import Blueprint, jsonify, request

ruta_persona =  Blueprint('ruta_persona',__name__)

@ruta_persona.route('/personas',methods = ['GET'])
def Obtener_Personas():
    try:
        persona = ServicioPersona.Get_personas()
        return jsonify(persona),200
    except Exception as err:
        print(f"Error al buscar persona: {err}")
        return "error del servidor.", 500
    
    
@ruta_persona.route('/persona/id/<tlf>',methods = ['GET'])
def Obtener_Persona_Tlf(tlf):
    try:
        persona = ServicioPersona.Obtener_Persona_tlf(tlf)
        return jsonify(persona),200
    except Exception as err:
        print(f"Error al obtener a la  persona: {err}")
        return "error del servidor.", 500
    
    
@ruta_persona.route('/persona/insertar', methods = ['POST'])
def Insertar_Persona():  
    try:
        data = request.get_json()
        nombre = data['nombre']
        phone = data['tlf']
        status = data['status']
        persona = ServicioPersona.Insertar_Personas(nombre,phone,status)
        return jsonify(persona),200
    except Exception as err:
        print(f"Error al insertar boton panico: {err}")
        return "error del servidor.", 500
    
    
    
@ruta_persona.route('/persona/eliminar/<tlf>',methods = ['DELETE'])
def Eliminar_Persona(tlf):
    try:
        persona = ServicioPersona.Eliminar_Persona(tlf)
        return jsonify(persona),200
    except Exception as err:
        print(f"Error al eliminar persona: {err}")
        return "error del servidor.", 500
    
@ruta_persona.route('/persona/actualizar/<tlf>', methods = ['PATCH'])
def Actualizar_Persona(tlf):
    
    try:
        verificar = ServicioPersona.verificar_Persona(tlf)
        
        if(verificar):
            data = request.get_json()
            nombre = data['nombre']
            phone = data['tlf']
            status = data['status']
            persona = ServicioPersona.Actualizar_Persona(nombre,phone,status,tlf)
            return jsonify(persona),200
        else:
            return tlf + "Esta persona no se encuentra registrada verifique nuevamente el tlf",400
    except Exception as err:
        print(f"Error al actualizar persona: {err}")
        return "error del servidor.", 500