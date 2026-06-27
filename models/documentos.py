from models import db

class DocumentoPersonal(db.Model):

    __tablename__ = "documentos_personal"

    id = db.Column(
        db.Integer,
        primary_key=True
    )
    personal_id = db.Column(    
        db.Integer,
        db.ForeignKey("personal.id"),
        nullable=False,
        unique=True
    )
    fotografia = db.Column(db.String(255))
    cv = db.Column(db.String(255))
    dpi_documento = db.Column(db.String(255))
    rtu = db.Column(db.String(255))
    titulo_basico = db.Column(db.String(255))
    titulo_diversificado = db.Column(db.String(255))
    titulo_universitario = db.Column(db.String(255))
    fecha_actualizacion = db.Column(db.DateTime,server_default=db.func.now(),onupdate=db.func.now())