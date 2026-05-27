from flask import render_template
from app.citas import bp_citas
from app.models.cita import Cita

@bp_citas.route('/')
def index():

    citas = Cita.query.all()

    return render_template(
        'citas/index.html',
        citas=citas
    )
