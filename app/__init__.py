from flask import Flask, render_template
from config import Config
from app.extensions import db, migrate, bootstrap

def create_app():

    app = Flask(__name__)
    app.config.from_object(Config)

    db.init_app(app)
    migrate.init_app(app, db)
    bootstrap.init_app(app)

    @app.route('/')
    def home():
        return render_template('home.html')

    from app.medicos import bp_medicos
    from app.pacientes import bp_pacientes
    from app.citas import bp_citas

    app.register_blueprint(
        bp_medicos,
        url_prefix='/medicos'
    )

    app.register_blueprint(
        bp_pacientes,
        url_prefix='/pacientes'
    )

    app.register_blueprint(
        bp_citas,
        url_prefix='/citas'
    )

    return app
