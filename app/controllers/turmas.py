from flask import Blueprint, jsonify, request
from ..database import db
from ..models import Turma, Professor

bp = Blueprint('turmas', __name__)

@bp.route('/', methods=['GET'])
def listar_turmas():
    """
    Listar todas as turmas
    ---
    tags:
      - Turmas
    responses:
      200:
        description: Lista de turmas
        schema:
          type: array
          items:
            type: object
            properties:
              id: {type: integer}
              nome: {type: string}
              professor_id: {type: integer}
    """
    turmas = Turma.query.all()
    return jsonify([t.to_dict() for t in turmas]), 200


@bp.route('/<int:id>', methods=['GET'])
def obter_turma(id):
    """
    Obter turma por ID
    ---
    tags:
      - Turmas
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Dados da turma
        schema:
          type: object
          properties:
            id: {type: integer}
            nome: {type: string}
            professor_id: {type: integer}
      404:
        description: Turma não encontrada
    """
    turma = Turma.query.get_or_404(id)
    return jsonify(turma.to_dict()), 200


@bp.route('/', methods=['POST'])
def criar_turma():
    """
    Criar uma nova turma
    ---
    tags:
      - Turmas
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
            nome: {type: string, example: "1º Ano A"}
            professor_id: {type: integer, example: 1}
    responses:
      201:
        description: Turma criada com sucesso
      400:
        description: Professor não encontrado
    """
    data = request.get_json() or {}
    if not data.get('nome'):
        return jsonify({'erro': "Campo 'nome' é obrigatório"}), 400
    if data.get('professor_id') is not None and not Professor.query.get(data['professor_id']):
        return jsonify({'erro': 'Professor não encontrado'}), 400
    turma = Turma(nome=data['nome'], professor_id=data.get('professor_id'))
    db.session.add(turma)
    db.session.commit()
    return jsonify(turma.to_dict()), 201


@bp.route('/<int:id>', methods=['PUT'])
def atualizar_turma(id):
    """
    Atualizar dados de uma turma
    ---
    tags:
      - Turmas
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
            nome: {type: string, example: "1º Ano B"}
            professor_id: {type: integer, example: 2}
    responses:
      200:
        description: Turma atualizada com sucesso
      400:
        description: Professor não encontrado
      404:
        description: Turma não encontrada
    """
    turma = Turma.query.get_or_404(id)
    data = request.get_json() or {}
    if 'nome' in data:
        turma.nome = data['nome']
    if 'professor_id' in data:
        if data['professor_id'] is not None and not Professor.query.get(data['professor_id']):
            return jsonify({'erro': 'Professor não encontrado'}), 400
        turma.professor_id = data['professor_id']
    db.session.commit()
    return jsonify(turma.to_dict()), 200


@bp.route('/<int:id>', methods=['DELETE'])
def excluir_turma(id):
    """
    Excluir uma turma
    ---
    tags:
      - Turmas
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Turma excluída com sucesso
      404:
        description: Turma não encontrada
    """
    turma = Turma.query.get_or_404(id)
    db.session.delete(turma)
    db.session.commit()
    return '', 204
