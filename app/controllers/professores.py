from flask import Blueprint, jsonify, request
from ..models import Professor
from ..database import db

bp = Blueprint('professores', __name__)

@bp.route('/', methods=['GET'])
def listar_professores():
    """
    Listar todos os professores
    ---
    tags:
      - Professores
    responses:
      200:
        description: Lista de professores
        schema:
          type: array
          items:
            type: object
            properties:
              id: {type: integer}
              nome: {type: string}
              idade: {type: integer}
              materia: {type: string}
              observacoes: {type: string}
    """
    professores = Professor.query.all()
    return jsonify([p.to_dict() for p in professores]), 200


@bp.route('/<int:id>', methods=['GET'])
def obter_professor(id):
    """
    Obter professor por ID
    ---
    tags:
      - Professores
    parameters:
      - name: id
        in: path
        type: integer
        required: true
        description: ID do professor
    responses:
      200:
        description: Dados do professor
        schema:
          type: object
          properties:
            id: {type: integer}
            nome: {type: string}
            idade: {type: integer}
            materia: {type: string}
            observacoes: {type: string}
      404:
        description: Professor não encontrado
    """
    professor = Professor.query.get(id)
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404
    return jsonify(professor.to_dict()), 200


@bp.route('/', methods=['POST'])
def criar_professor():
    """
    Criar um novo professor
    ---
    tags:
      - Professores
    consumes:
      - application/json
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [nome]
          properties:
            nome: {type: string, example: "Carlos Souza"}
            idade: {type: integer, example: 35}
            materia: {type: string, example: "Matemática"}
            observacoes: {type: string, example: "Coordenador da área de exatas"}
    responses:
      201:
        description: Professor criado com sucesso
    """
    data = request.get_json() or {}
    novo = Professor(
        nome=data.get('nome'),
        idade=data.get('idade'),
        materia=data.get('materia'),
        observacoes=data.get('observacoes')
    )
    db.session.add(novo)
    db.session.commit()
    return jsonify(novo.to_dict()), 201


@bp.route('/<int:id>', methods=['PUT'])
def atualizar_professor(id):
    """
    Atualizar um professor existente
    ---
    tags:
      - Professores
    parameters:
      - name: id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nome: {type: string, example: "João Silva"}
            idade: {type: integer, example: 40}
            materia: {type: string, example: "História"}
            observacoes: {type: string, example: "Novo coordenador pedagógico"}
    responses:
      200:
        description: Professor atualizado com sucesso
      404:
        description: Professor não encontrado
    """
    professor = Professor.query.get(id)
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404
    data = request.get_json() or {}
    professor.nome = data.get('nome', professor.nome)
    professor.idade = data.get('idade', professor.idade)
    professor.materia = data.get('materia', professor.materia)
    professor.observacoes = data.get('observacoes', professor.observacoes)
    db.session.commit()
    return jsonify(professor.to_dict()), 200


@bp.route('/<int:id>', methods=['DELETE'])
def deletar_professor(id):
    """
    Deletar professor
    ---
    tags:
      - Professores
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Professor deletado com sucesso
      404:
        description: Professor não encontrado
    """
    professor = Professor.query.get(id)
    if not professor:
        return jsonify({"error": "Professor não encontrado"}), 404
    db.session.delete(professor)
    db.session.commit()
    return jsonify({"message": "Professor deletado com sucesso!"}), 200
