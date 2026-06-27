from flask import Blueprint, current_app, render_template, request, redirect, url_for, send_from_directory, flash
from datetime import datetime
import os
from werkzeug.utils import secure_filename
from models import db
from models.personal import Personal
from models.documentos import DocumentoPersonal

documentos_bp = Blueprint(
    "documentos",
    __name__,
    url_prefix="/documentos"
)

ALLOWED_EXTENSIONS = {
    "pdf",
    "jpg",
    "jpeg",
    "png"
}

def archivo_permitido(nombre_archivo):
    return ("." in nombre_archivo and nombre_archivo.rsplit(".", 1)[1].lower() in ALLOWED_EXTENSIONS)

def guardar_archivo(archivo,carpeta,empleado_id):
    if not archivo:
        return None
    if not archivo_permitido(archivo.filename):
        flash("Formato no permitido. Solo PDF, JPG, JPEG y PNG.","danger")
        return None
    nombre_original = secure_filename(archivo.filename)
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    nombre_final = (f"{empleado_id}_{timestamp}_{nombre_original}")
    ruta = os.path.join(current_app.config["UPLOAD_FOLDER"],carpeta)
    os.makedirs(ruta,exist_ok=True)
    archivo.save(os.path.join(ruta,nombre_final))
    return nombre_final

@documentos_bp.route("/<int:personal_id>",methods=["GET", "POST"])
def gestionar(personal_id):
    empleado = Personal.query.get_or_404(personal_id)
    documentos = DocumentoPersonal.query.filter_by(personal_id=personal_id).first()

    if not documentos:
        documentos = DocumentoPersonal(personal_id=personal_id)
        db.session.add(documentos)
        db.session.commit()
    if request.method == "POST":
        foto = request.files.get("fotografia")
        cv = request.files.get("cv")
        dpi = request.files.get("dpi")
        rtu = request.files.get("rtu")
        basico = request.files.get("titulo_basico")
        diversificado = request.files.get("titulo_diversificado")
        universitario = request.files.get("titulo_universitario")
        if foto:
            documentos.fotografia = guardar_archivo(foto,"fotografias",personal_id)
        if cv:
            documentos.cv = guardar_archivo(cv,"cv",personal_id)
        if dpi:
            documentos.dpi_documento = guardar_archivo(dpi,"dpi",personal_id)
        if rtu:
            documentos.rtu = guardar_archivo(rtu,"rtu",personal_id)
        if basico:
            documentos.titulo_basico = guardar_archivo(basico,"titulo_basico",personal_id)
        if diversificado:
            documentos.titulo_diversificado = guardar_archivo(diversificado,"titulo_diversificado",personal_id)
        if universitario:
            documentos.titulo_universitario = guardar_archivo(universitario,"titulo_universitario",personal_id)
        db.session.commit()
        return redirect(url_for("documentos.gestionar",personal_id=personal_id))
    return render_template("documentos/gestionar.html",empleado=empleado,documentos=documentos)

@documentos_bp.route("/descargar/<carpeta>/<archivo>")
def descargar(carpeta,archivo):
    ruta = os.path.join(current_app.config["UPLOAD_FOLDER"],carpeta)
    return send_from_directory(ruta,archivo)