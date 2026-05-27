from app.extensions import db

class Paciente(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    telefono = db.Column(db.String(20))

    citas = db.relationship('Cita', backref='paciente', lazy=True)
