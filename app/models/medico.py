from app.extensions import db

class Medico(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100))
    especialidad = db.Column(db.String(100))

    citas = db.relationship('Cita', backref='medico', lazy=True)
