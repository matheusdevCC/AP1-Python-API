from ..database import db

class Turma(db.Model):
    __tablename__ = 'turmas'
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    professor_id = db.Column(db.Integer, db.ForeignKey('professores.id'), nullable=True)

    alunos = db.relationship('Aluno', backref='turma', lazy=True)

    def to_dict(self):
        return {'id': self.id, 'nome': self.nome, 'professor_id': self.professor_id}
