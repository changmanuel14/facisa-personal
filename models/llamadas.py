from models import db

class LlamadaAtencion(db.Model):

    __tablename__ = "llamadas_atencion"

    id = db.Column(db.Integer,primary_key=True)
    personal_id = db.Column(db.Integer,db.ForeignKey("personal.id"),nullable=False)
    fecha = db.Column(db.Date,nullable=False)
    hora = db.Column(db.Time,nullable=False)
    motivo = db.Column(db.Text,nullable=False)
    documento = db.Column(db.String(255))
    fecha_registro = db.Column(db.DateTime,server_default=db.func.now())