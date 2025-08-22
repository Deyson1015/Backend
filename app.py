
from flask import Flask
import os
from dotenv import load_dotenv
from Backend.Database.conexion import init_db
from Backend.Controllers.producto_controller import producto_bp


# Cargar variables de entorno
load_dotenv()

app = Flask(__name__, template_folder=os.path.join('Frontend', 'templates'), static_folder=os.path.join('Frontend', 'static'))


# Configuración de la base de datos desde .env
app.config['MYSQL_HOST'] = os.getenv('DB_HOST')
app.config['MYSQL_USER'] = os.getenv('DB_USER')
app.config['MYSQL_PASSWORD'] = os.getenv('DB_PASSWORD')
app.config['MYSQL_DB'] = os.getenv('DB_NAME')
app.config['MYSQL_CURSORCLASS'] = 'DictCursor'

# Inicializamos la conexión
mysql = init_db(app)

# Registramos el Blueprint del controlador
app.register_blueprint(producto_bp)


if __name__ == '__main__':
    app.run(debug=True)