from models import db

class Personal(db.Model):

    __tablename__ = "personal"
    id = db.Column(db.Integer, primary_key=True)
    nombres = db.Column(db.String(100), nullable=False)
    apellidos = db.Column(db.String(100), nullable=False)
    fecha_nacimiento = db.Column(db.Date, nullable=False)
    profesion = db.Column(db.String(100))
    sexo = db.Column(db.String(20), nullable=False)
    dpi = db.Column(db.String(20), nullable=False, unique=True)
    direccion = db.Column(db.Text, nullable=False)
    nacionalidad = db.Column(db.String(50), nullable=False)
    religion = db.Column(db.String(50))
    etnia = db.Column(db.String(50))
    capacidad_especial = db.Column(db.String(255))
    correo = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=False)
    celular = db.Column(db.String(20))
    emergencia_nombre = db.Column(db.String(150))
    emergencia_telefono = db.Column(db.String(20))
    emergencia_parentesco = db.Column(db.String(50))
    fecha_creacion = db.Column(
        db.DateTime,
        server_default=db.func.now()
    )
    codigo_empleado = db.Column(db.String(20))
    cargo = db.Column(db.String(100))
    fecha_contratacion = db.Column(db.Date)
    estado = db.Column(db.String(20), default='Activo')
    llamadas_atencion = db.relationship("LlamadaAtencion",backref="personal",cascade="all, delete-orphan")

    def nombre_completo(self):
        return f"{self.nombres} {self.apellidos}"

documentos = db.relationship("DocumentoPersonal",backref="personal",uselist=False,cascade="all, delete-orphan")