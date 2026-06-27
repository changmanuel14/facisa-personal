from datetime import datetime
from flask import Blueprint, render_template, request, redirect, url_for, current_app, send_from_directory
from models import db
from models.llamadas import LlamadaAtencion
from models.personal import Personal
import os
from werkzeug.utils import secure_filename

llamadas_bp = Blueprint("llamadas",__name__,url_prefix="/llamadas")

def guardar_documento_llamada(archivo,empleado_id):
    if not archivo:
        return None
    nombre = secure_filename(archivo.filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_final = (f"{empleado_id}_{timestamp}_{nombre}")
    ruta = os.path.join(current_app.config["UPLOAD_FOLDER"],"llamadas")
    os.makedirs(ruta,exist_ok=True)
    archivo.save(os.path.join(ruta,nombre_final))
    return nombre_final

@llamadas_bp.route("/crear/<int:personal_id>",methods=["GET", "POST"])
def crear(personal_id):
    empleado = Personal.query.get_or_404(personal_id)
    if request.method == "POST":
        archivo = request.files.get("documento")
        nombre_archivo = None
        if archivo:
            nombre_archivo = (guardar_documento_llamada(archivo,personal_id))
        llamada = LlamadaAtencion(personal_id=personal_id,fecha=datetime.now().date(),hora=datetime.now().time(),motivo=request.form["motivo"],documento=nombre_archivo)
        db.session.add(llamada)
        db.session.commit()
        return redirect(url_for("personal.detalle",id=personal_id))
    return render_template("llamadas/crear.html",empleado=empleado)

@llamadas_bp.route("/eliminar/<int:id>")
def eliminar(id):
    llamada = LlamadaAtencion.query.get_or_404(id)
    empleado_id = llamada.personal_id
    if llamada.documento:
        ruta = os.path.join(current_app.config["UPLOAD_FOLDER"],"llamadas",llamada.documento)
        if os.path.exists(ruta):
            os.remove(ruta)
    db.session.delete(llamada)
    db.session.commit()
    return redirect(url_for("personal.detalle",id=empleado_id))

@llamadas_bp.route("/documento/<archivo>")
def documento(archivo):
    ruta = os.path.join(current_app.config["UPLOAD_FOLDER"],"llamadas")
    return send_from_directory(ruta,archivo)