from db import db

class Servicos(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    nome = db.Column(db.String(100), nullable=False)
    preco = db.Column(db.Float, nullable=False)
    duracao = db.Column(db.Integer, nullable=False)

    def as_dict(self):
        return {
            'id': self.id,
            'nome': self.nome,
            'preco': self.preco,
            'duracao': self.duracao
        }