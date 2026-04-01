from flask import Flask
from flask_cors import CORS
from backend.config import config_dict


from backend.rutas.municipio_ruta import municipio_bp


# Otros Blueprints (Se recomienda pasar estos nombres a snake_case a futuro)
from backend.rutas.estados_ruta import ruta_estados
from backend.rutas.camara_ruta import ruta_camara
from backend.rutas.modem_ruta import ruta_modem
from backend.rutas.persona_ruta import ruta_persona
from backend.rutas.punto_panico_ruta import ruta_panico
from backend.rutas.auditoria_ruta import ruta_auditoria
from backend.rutas.punto_camara_ruta import ruta_Punto_camara
from backend.rutas.modem_history_ruta import ruta_History
from backend.rutas.tickets_ruta import ruta_tickets
from backend.rutas.camara_history_ruta import ruta_History_camara
from backend.rutas.operatividad_ruta import ruta_operatividad

def create_app(config_name='development'):
    app = Flask(__name__)
    
    # Habilitar CORS para comunicación con el Frontend
    CORS(app)
    
    # Configuración del servidor
    app.config.from_object(config_dict[config_name])
    app.config['JSON_AS_ASCII'] = False

    # Registro de Blueprints con prefijo /api
    # Nota: 'municipio_bp' es el nombre que definimos en municipio_ruta.py
    app.register_blueprint(municipio_bp, url_prefix='/api')
    
    app.register_blueprint(ruta_estados, url_prefix='/api')
    app.register_blueprint(ruta_camara, url_prefix='/api')
    app.register_blueprint(ruta_modem, url_prefix='/api')
    app.register_blueprint(ruta_panico, url_prefix='/api')
    app.register_blueprint(ruta_persona, url_prefix='/api')
    app.register_blueprint(ruta_auditoria, url_prefix='/api')
    app.register_blueprint(ruta_Punto_camara, url_prefix='/api')
    app.register_blueprint(ruta_History, url_prefix='/api')
    app.register_blueprint(ruta_tickets, url_prefix='/api')
    app.register_blueprint(ruta_History_camara, url_prefix='/api')
    app.register_blueprint(ruta_operatividad, url_prefix='/api')

    @app.errorhandler(404)
    def pagina_no_encontrada(error):
        return {"error": "La ruta solicitada no existe."}, 404

    return app

# Instancia global para producción
app = create_app()

if __name__ == '__main__':
    # Ejecución en modo desarrollo
    app.run(debug=True, host='0.0.0.0', port=5000)
