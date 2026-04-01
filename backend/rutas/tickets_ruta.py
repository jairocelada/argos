from backend.servicios.ServicioTickets import ServicioTickets
from flask import Blueprint, jsonify, request

ruta_tickets = Blueprint('ruta_ticket',__name__)

@ruta_tickets.route('/Tickets/Obtener',methods=['GET'])
def Get_Tickets():
    try:
        ticket = ServicioTickets.get_Tickets()
        return jsonify(ticket),200
    except Exception as err:
        print(f"Error in municipios: {err}")
        
        return "error del servidor.", 500