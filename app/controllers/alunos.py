from flask import Blueprint, jsonify, request
from ..database import db
from ..models import Aluno, Turma

bp = Blueprint('alunos', __name__)

@bp.route('/', methods=['GET'])
def listar_alunos():
    """
    Listar todos os alunos
    ---
    tags:
      - Alunos
    responses:
      200:
        description: Lista de alunos cadastrados
        schema:
          type: array
          items:
            type: object
            properties:
              id: {type: integer}
              nome: {type: string}
              turma_id: {type: integer}
    """
    alunos = Aluno.query.all()
    return jsonify([a.to_dict() for a in alunos]), 200


@bp.route('/<int:id>', methods=['GET'])
def obter_aluno(id):
    """
    Obter um aluno pelo ID
    ---
    tags:
      - Alunos
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Dados do aluno
        schema:
          type: object
          properties:
            id: {type: integer}
            nome: {type: string}
            turma_id: {type: integer}
      404:
        description: Aluno não encontrado
    """
    aluno = Aluno.query.get_or_404(id)
    return jsonify(aluno.to_dict()), 200


@bp.route('/', methods=['POST'])
def criar_aluno():
    """
    Criar um novo aluno
    ---
    tags:
      - Alunos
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
            nome: {type: string, example: "Lucas Oliveira"}
            turma_id: {type: integer, example: 1}
    responses:
      201:
        description: Aluno criado com sucesso
      400:
        description: Erro nos dados enviados
    """
    data = request.get_json() or {}
    if not data.get('nome'):
        return jsonify({'erro': "Campo 'nome' é obrigatório"}), 400
    if data.get('turma_id') is not None and not Turma.query.get(data['turma_id']):
        return jsonify({'erro': 'Turma não encontrada'}), 400
    aluno = Aluno(nome=data['nome'], turma_id=data.get('turma_id'))
    db.session.add(aluno)
    db.session.commit()
    return jsonify(aluno.to_dict()), 201


@bp.route('/<int:id>', methods=['PUT'])
def atualizar_aluno(id):
    """
    Atualizar dados de um aluno
    ---
    tags:
      - Alunos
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
            nome: {type: string, example: "Mariana Silva"}
            turma_id: {type: integer, example: 2}
    responses:
      200:
        description: Aluno atualizado com sucesso
      400:
        description: Turma não encontrada
      404:
        description: Aluno não encontrado
    """
    aluno = Aluno.query.get_or_404(id)
    data = request.get_json() or {}
    if 'nome' in data:
        aluno.nome = data['nome']
    if 'turma_id' in data:
        if data['turma_id'] is not None and not Turma.query.get(data['turma_id']):
            return jsonify({'erro': 'Turma não encontrada'}), 400
        aluno.turma_id = data['turma_id']
    db.session.commit()
    return jsonify(aluno.to_dict()), 200


@bp.route('/<int:id>', methods=['DELETE'])
def excluir_aluno(id):
    """
    Excluir um aluno
    ---
    tags:
      - Alunos
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      204:
        description: Aluno excluído com sucesso
      404:
        description: Aluno não encontrado
    """
    aluno = Aluno.query.get_or_404(id)
    db.session.delete(aluno)
    db.session.commit()
    return '', 204
