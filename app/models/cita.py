from app.extensions import db

class Cita(db.Model):

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.String(20))
    hora = db.Column(db.String(20))

    medico_id = db.Column(
        db.Integer,
        db.ForeignKey('medico.id')
    )

    paciente_id = db.Column(
        db.Integer,
        db.ForeignKey('paciente.id')
    )
