from db import db

class Pagamentos(db.Model):
    id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    valor = db.Column(db.Float, nullable=False)
    forma_pagamento = db.Column(db.String(50), nullable=False)
    status_pagamento = db.Column(db.String(50), nullable=False)

    agendamento_id = db.Column(db.Integer, db.ForeignKey('agendamentos.id'), nullable=False)

    agendamento = db.relationship('Agendamentos', backref='pagamentos')

    def as_dict(self):
        return {
            'id': self.id,
            'valor': self.valor,
            'forma_pagamento': self.forma_pagamento,
            'status_pagamento': self.status_pagamento,
            'agendamento_id': self.agendamento_id
        }