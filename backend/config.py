from decouple import config

DB_SCHEMA = config('DB_SCHEMA', default='public')

class Config:
    """Configuración base compartida."""
    SECRET_KEY = config('SECRET_KEY', default='clave-secreta-segura')
    # Evita que Flask convierta caracteres UTF-8 en códigos ASCII
    JSON_AS_ASCII = False

class DevelopmentConfig(Config):
    """Configuración para el entorno de desarrollo."""
    DEBUG = True
    # Útil para ver errores de base de datos detallados en consola
    SQLALCHEMY_RECORD_QUERIES = True 

class ProductionConfig(Config):
    """Configuración para el entorno de producción."""
    DEBUG = False
    TESTING = False

# Diccionario para mapear los entornos
config_dict = {
    'development': DevelopmentConfig,
    'production': ProductionConfig,
    'default': DevelopmentConfig
}
