from flask import Flask
from flasgger import Swagger
from .database import db

def create_app():
    app = Flask(__name__)
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///data.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    # Inicializa banco
    db.init_app(app)

    # Configuração do Swagger
    swagger = Swagger(app, template={
        "swagger": "2.0",
        "info": {
            "title": "API Flask MVC - AP1",
            "description": "Documentação da API com Swagger - CRUD de Professores, Alunos e Turmas",
            "version": "1.0.0"
        },
        "basePath": "/",
        "schemes": ["http"]
    })

    with app.app_context():
        
        from .models import Professor, Turma, Aluno
        db.create_all()

        
        from .controllers.professores import bp as professores_bp
        from .controllers.turmas import bp as turmas_bp
        from .controllers.alunos import bp as alunos_bp

        app.register_blueprint(professores_bp, url_prefix='/professores')
        app.register_blueprint(turmas_bp, url_prefix='/turmas')
        app.register_blueprint(alunos_bp, url_prefix='/alunos')

    return app
