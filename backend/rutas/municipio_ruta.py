from flask import Blueprint, request, jsonify
from backend.servicios.municipio_servicio import MunicipioServicio

municipio_bp = Blueprint('municipio_ruta', __name__)

@municipio_bp.route('/municipios', methods=['GET'])
def get_all():
    data, status = MunicipioServicio.get_municipios()
    return jsonify(data), status

@municipio_bp.route('/municipios/<int:id_municipio>', methods=['GET'])
def get_one(id_municipio):
    data, status = MunicipioServicio.get_municipio(id_municipio)
    return jsonify(data), status

@municipio_bp.route('/municipios', methods=['POST'])
def create():
    body = request.get_json()
    res, status = MunicipioServicio.create_municipio(
        body.get('nombre'), 
        body.get('id_estado')
    )
    return jsonify({"mensaje": res}), status

@municipio_bp.route('/municipios/<int:id_municipio>', methods=['PATCH'])
def update(id_municipio):
    body = request.get_json()
    res, status = MunicipioServicio.update_municipio(
        id_municipio, 
        body.get('nombre'), 
        body.get('id_estado')
    )
    return jsonify({"mensaje": res}), status

@municipio_bp.route('/municipios/<int:id_municipio>', methods=['DELETE'])
def delete(id_municipio):
    res, status = MunicipioServicio.delete_municipio(id_municipio)
    return jsonify({"mensaje": res}), status
