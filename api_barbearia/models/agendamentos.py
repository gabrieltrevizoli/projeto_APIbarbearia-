from db import db

class Agendamentos(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    data_horario = db.Column(db.String(50), nullable=False)
    status = db.Column(db.String(50), nullable=False)

    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)
    barbeiro_id = db.Column(db.Integer, db.ForeignKey('barbeiros.id'), nullable=False)
    servico_id = db.Column(db.Integer, db.ForeignKey('servicos.id'), nullable=False)

    cliente = db.relationship('Clientes', backref='agendamentos')
    barbeiro = db.relationship('Barbeiros', backref='agendamentos')
    servico = db.relationship('Servicos', backref='agendamentos')

    def as_dict(self):
        return {
            'id': self.id,
            'data_horario': self.data_horario,
            'status': self.status,
            'cliente_id': self.cliente_id,
            'barbeiro_id': self.barbeiro_id,
            'servico_id': self.servico_id
        }