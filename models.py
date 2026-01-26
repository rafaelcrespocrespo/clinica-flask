from app import db

class Medico(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    dni = db.Column(db.String(12), unique=True, nullable=False)
    nombre = db.Column(db.String(80), nullable=False)
    especialidad = db.Column(db.String(80))
    telefono = db.Column(db.String(20))
    email = db.Column(db.String(120))
    pacientes = db.relationship("Paciente", backref="medico", lazy=True)

class Paciente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    historia_clinica = db.Column(db.String(20), unique=True, nullable=False)
    nombre = db.Column(db.String(80), nullable=False)
    edad = db.Column(db.Integer)
    telefono = db.Column(db.String(20))
    medico_id = db.Column(db.Integer, db.ForeignKey('medico.id'))
    estado_salud = db.Column(db.Integer)

