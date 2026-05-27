from flask import render_template
from app.pacientes import bp_pacientes
from app.models.paciente import Paciente

@bp_pacientes.route('/')
def index():

    pacientes = Paciente.query.all()

    return render_template(
        'pacientes/index.html',
        pacientes=pacientes
    )
