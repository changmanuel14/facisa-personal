from flask import Blueprint, render_template, request, redirect, url_for
from models import db
from models.personal import Personal
from models.documentos import DocumentoPersonal

personal_bp = Blueprint(
    "personal",
    __name__,
    url_prefix="/personal"
)

@personal_bp.route("/")
def listado():
    personal = Personal.query.order_by(
        Personal.apellidos
    ).all()

    return render_template(
        "personal/listado.html",
        personal=personal
    )
    
@personal_bp.route("/crear", methods=["GET", "POST"])
def crear():
    if request.method == "POST":
        empleado = Personal(
            nombres=request.form["nombres"],
            apellidos=request.form["apellidos"],
            fecha_nacimiento=request.form["fecha_nacimiento"],
            profesion=request.form["profesion"],
            fecha_contratacion=request.form["fecha_contratacion"] or None,
            sexo=request.form["sexo"],
            dpi=request.form["dpi"],
            direccion=request.form["direccion"],
            nacionalidad=request.form["nacionalidad"],
            religion=request.form["religion"],
            etnia=request.form["etnia"],
            capacidad_especial=request.form["capacidad_especial"],
            correo=request.form["correo"],
            telefono=request.form["telefono"],
            celular=request.form["celular"],
            emergencia_nombre=request.form["emergencia_nombre"],
            emergencia_telefono=request.form["emergencia_telefono"],
            emergencia_parentesco=request.form["emergencia_parentesco"]
        )
        db.session.add(empleado)
        db.session.commit()
        return redirect(url_for("personal.listado"))
    return render_template("personal/crear.html")

@personal_bp.route("/editar/<int:id>", methods=["GET", "POST"])
def editar(id):
    empleado = Personal.query.get_or_404(id)
    if request.method == "POST":
        empleado.nombres = request.form["nombres"]
        empleado.apellidos = request.form["apellidos"]
        empleado.fecha_nacimiento = request.form[
            "fecha_nacimiento"
        ]
        empleado.profesion = request.form["profesion"]
        empleado.fecha_contratacion = (request.form["fecha_contratacion"] or None)
        empleado.sexo = request.form["sexo"]
        empleado.dpi = request.form["dpi"]
        empleado.direccion = request.form["direccion"]
        empleado.nacionalidad = request.form[
            "nacionalidad"
        ]
        empleado.religion = request.form["religion"]
        empleado.etnia = request.form["etnia"]
        empleado.capacidad_especial = request.form[
            "capacidad_especial"
        ]
        empleado.correo = request.form["correo"]
        empleado.telefono = request.form["telefono"]
        empleado.celular = request.form["celular"]
        empleado.emergencia_nombre = request.form[
            "emergencia_nombre"
        ]
        empleado.emergencia_telefono = request.form[
            "emergencia_telefono"
        ]
        empleado.emergencia_parentesco = request.form[
            "emergencia_parentesco"
        ]
        db.session.commit()
        return redirect(url_for("personal.listado"))
    return render_template("personal/editar.html", empleado=empleado)
    
@personal_bp.route("/eliminar/<int:id>")
def eliminar(id):
    empleado = Personal.query.get_or_404(id)
    db.session.delete(empleado)
    db.session.commit()
    return redirect(url_for("personal.listado"))

@personal_bp.route("/detalle/<int:id>")
def detalle(id):
    empleado = Personal.query.get_or_404(id)
    documentos = DocumentoPersonal.query.filter_by(personal_id=id).first()
    return render_template("personal/detalle.html",empleado=empleado,documentos=documentos)