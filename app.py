from config import Config
from flask import Flask, render_template, flash, redirect, request
from flask_migrate import Migrate
from models import db
from models.documentos import DocumentoPersonal
from models.llamadas import LlamadaAtencion
from routes.documentos import documentos_bp
from routes.llamadas import llamadas_bp
from routes.personal import personal_bp
from werkzeug.exceptions import RequestEntityTooLarge


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

migrate = Migrate(app, db)
app.register_blueprint(personal_bp)
app.register_blueprint(documentos_bp)
app.register_blueprint(llamadas_bp)
from models.personal import Personal

@app.route("/")
def dashboard():

    total = Personal.query.count()
    return render_template("dashboard.html",total=total)

@app.errorhandler(RequestEntityTooLarge)
def archivo_muy_grande(error):
    flash("El archivo excede el tamaño máximo permitido (10 MB).","danger")
    return redirect(request.url)

# --- Bloque de ejecución directa (Opcional) ---
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5007, threaded=True, debug=True)