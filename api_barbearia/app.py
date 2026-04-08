from flask import Flask, jsonify, request
from flask_migrate import Migrate
from db import db

from models.clientes import Clientes
from models.barbeiros import Barbeiros
from models.servicos import Servicos
from models.agendamentos import Agendamentos
from models.pagamentos import Pagamentos

app = Flask(__name__)

app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
app.config["SQLALCHEMY_DATABASE_URI"] = "mysql+mysqlconnector://root:root@localhost/api_barbearia"

db.init_app(app)
migrate = Migrate(app, db)

@app.route('/')
def ola():
    return "<h1>API Barbearia funcionando!</h1>"


# clientes POST
@app.route('/clientes', methods=["POST"])
def criar_cliente():
    data = request.get_json()

    novo_cliente = Clientes(
        nome=data.get("nome"),
        telefone=data.get("telefone"),
        email=data.get("email")
    )

    db.session.add(novo_cliente)
    db.session.commit()

    return jsonify({
        "message": "Cliente criado com sucesso!",
        "cliente": novo_cliente.as_dict()
    }), 201


# listar clientes GET
@app.route('/clientes', methods=["GET"])
def listar_clientes():
    clientes = Clientes.query.all()

    return jsonify({
        "clientes": [c.as_dict() for c in clientes],
        "total": len(clientes)
    })

# buscar cliente por id GET /clientes/<int:id>
@app.route('/clientes/<int:id>', methods=["GET"])
def buscar_cliente(id):
    cliente = Clientes.query.get(id)

    if not cliente:
        return jsonify({"message": "Cliente não encontrado"}), 404

    return jsonify(cliente.as_dict())

# atualizar cliente PUT /clientes/<int:id>
@app.route('/clientes/<int:id>', methods=["PUT"])
def atualizar_cliente(id):
    cliente = Clientes.query.get(id)

    if not cliente:
        return jsonify({"message": "Cliente não encontrado"}), 404

    data = request.get_json()

    cliente.nome = data.get("nome", cliente.nome)
    cliente.telefone = data.get("telefone", cliente.telefone)
    cliente.email = data.get("email", cliente.email)

    db.session.commit()

    return jsonify({
        "message": "Cliente atualizado com sucesso!",
        "cliente": cliente.as_dict()
    })

# deletar cliente DELETE /clientes/<int:id>
@app.route('/clientes/<int:id>', methods=["DELETE"])
def deletar_cliente(id):
    cliente = Clientes.query.get(id)

    if not cliente:
        return jsonify({"message": "Cliente não encontrado"}), 404

    db.session.delete(cliente)
    db.session.commit()

    return jsonify({"message": "Cliente deletado com sucesso!"})

# barbeiros POST
@app.route('/barbeiros', methods=["POST"])
def criar_barbeiro():
    data = request.get_json()

    novo_barbeiro = Barbeiros(
        nome=data.get("nome"),
        especialidade=data.get("especialidade"),
        telefone=data.get("telefone")
    )

    db.session.add(novo_barbeiro)
    db.session.commit()

    return jsonify({
        "message": "Barbeiro criado com sucesso!",
        "barbeiro": novo_barbeiro.as_dict()
    }), 201

# listar barbeiros GET
@app.route('/barbeiros', methods=["GET"])
def listar_barbeiros():
    barbeiros = Barbeiros.query.all()

    return jsonify({
        "barbeiros": [b.as_dict() for b in barbeiros],
        "total": len(barbeiros)
    })

# buscar barbeiro por id GET /barbeiros/<int:id>
@app.route('/barbeiros/<int:id>', methods=["GET"])
def buscar_barbeiro(id):
    barbeiro = Barbeiros.query.get(id)

    if not barbeiro:
        return jsonify({"message": "Barbeiro não encontrado"}), 404

    return jsonify(barbeiro.as_dict())


# atualizar barbeiro PUT /barbeiros/<int:id>
@app.route('/barbeiros/<int:id>', methods=["PUT"])
def atualizar_barbeiro(id):
    barbeiro = Barbeiros.query.get(id)

    if not barbeiro:
        return jsonify({"message": "Barbeiro não encontrado"}), 404

    data = request.get_json()

    barbeiro.nome = data.get("nome", barbeiro.nome)
    barbeiro.especialidade = data.get("especialidade", barbeiro.especialidade)
    barbeiro.telefone = data.get("telefone", barbeiro.telefone)

    db.session.commit()

    return jsonify({
        "message": "Barbeiro atualizado com sucesso!",
        "barbeiro": barbeiro.as_dict()
    })

# deletar barbeiro DELETE /barbeiros/<int:id>
@app.route('/barbeiros/<int:id>', methods=["DELETE"])
def deletar_barbeiro(id):
    barbeiro = Barbeiros.query.get(id)

    if not barbeiro:
        return jsonify({"message": "Barbeiro não encontrado"}), 404

    db.session.delete(barbeiro)
    db.session.commit()

    return jsonify({"message": "Barbeiro deletado com sucesso!"})

# serviços POST
@app.route('/servicos', methods=["POST"])
def criar_servico():
    data = request.get_json()

    novo_servico = Servicos(
        nome=data.get("nome"),
        preco=data.get("preco"),
        duracao=data.get("duracao")
    )

    db.session.add(novo_servico)
    db.session.commit()

    return jsonify({
        "message": "Serviço criado com sucesso!",
        "servico": novo_servico.as_dict()
    }), 201


# listar serviços GET
@app.route('/servicos', methods=["GET"])
def listar_servicos():
    servicos = Servicos.query.all()

    return jsonify({
        "servicos": [s.as_dict() for s in servicos],
        "total": len(servicos)
    })


# buscar serviço por id
@app.route('/servicos/<int:id>', methods=["GET"])
def buscar_servico(id):
    servico = Servicos.query.get(id)

    if not servico:
        return jsonify({"message": "Serviço não encontrado"}), 404

    return jsonify(servico.as_dict())


# atualizar serviço
@app.route('/servicos/<int:id>', methods=["PUT"])
def atualizar_servico(id):
    servico = Servicos.query.get(id)

    if not servico:
        return jsonify({"message": "Serviço não encontrado"}), 404

    data = request.get_json()

    servico.nome = data.get("nome", servico.nome)
    servico.preco = data.get("preco", servico.preco)
    servico.duracao = data.get("duracao", servico.duracao)

    db.session.commit()

    return jsonify({
        "message": "Serviço atualizado com sucesso!",
        "servico": servico.as_dict()
    })

# deletar serviço
@app.route('/servicos/<int:id>', methods=["DELETE"])
def deletar_servico(id):
    servico = Servicos.query.get(id)

    if not servico:
        return jsonify({"message": "Serviço não encontrado"}), 404

    db.session.delete(servico)
    db.session.commit()

    return jsonify({"message": "Serviço deletado com sucesso!"})

# agendamentos POST
@app.route('/agendamentos', methods=["POST"])
def criar_agendamento():
    data = request.get_json()

    novo_agendamento = Agendamentos(
        data_horario=data.get("data_horario"),
        status=data.get("status"),
        cliente_id=data.get("cliente_id"),
        barbeiro_id=data.get("barbeiro_id"),
        servico_id=data.get("servico_id")
    )

    db.session.add(novo_agendamento)
    db.session.commit()

    return jsonify({
        "message": "Agendamento criado com sucesso!",
        "agendamento": novo_agendamento.as_dict()
    }), 201

# listar agendamentos
@app.route('/agendamentos', methods=["GET"])
def listar_agendamentos():
    agendamentos = Agendamentos.query.all()

    return jsonify({
        "agendamentos": [a.as_dict() for a in agendamentos],
        "total": len(agendamentos)
    })

# buscar por id
@app.route('/agendamentos/<int:id>', methods=["GET"])
def buscar_agendamento(id):
    agendamento = Agendamentos.query.get(id)

    if not agendamento:
        return jsonify({"message": "Agendamento não encontrado"}), 404

    return jsonify(agendamento.as_dict())

# atualizar
@app.route('/agendamentos/<int:id>', methods=["PUT"])
def atualizar_agendamento(id):
    agendamento = Agendamentos.query.get(id)

    if not agendamento:
        return jsonify({"message": "Agendamento não encontrado"}), 404

    data = request.get_json()

    agendamento.data_horario = data.get("data_horario", agendamento.data_horario)
    agendamento.status = data.get("status", agendamento.status)
    agendamento.cliente_id = data.get("cliente_id", agendamento.cliente_id)
    agendamento.barbeiro_id = data.get("barbeiro_id", agendamento.barbeiro_id)
    agendamento.servico_id = data.get("servico_id", agendamento.servico_id)

    db.session.commit()

    return jsonify({
        "message": "Agendamento atualizado com sucesso!",
        "agendamento": agendamento.as_dict()
    })

# deletar
@app.route('/agendamentos/<int:id>', methods=["DELETE"])
def deletar_agendamento(id):
    agendamento = Agendamentos.query.get(id)

    if not agendamento:
        return jsonify({"message": "Agendamento não encontrado"}), 404

    db.session.delete(agendamento)
    db.session.commit()

    return jsonify({"message": "Agendamento deletado com sucesso!"})
# pagamentos POST
@app.route('/pagamentos', methods=["POST"])
def criar_pagamento():
    data = request.get_json()

    novo_pagamento = Pagamentos(
        valor=data.get("valor"),
        forma_pagamento=data.get("forma_pagamento"),
        status_pagamento=data.get("status_pagamento"),
        agendamento_id=data.get("agendamento_id")
    )

    db.session.add(novo_pagamento)
    db.session.commit()

    return jsonify({
        "message": "Pagamento registrado com sucesso!",
        "pagamento": novo_pagamento.as_dict()
    }), 201

# listar pagamentos
@app.route('/pagamentos', methods=["GET"])
def listar_pagamentos():
    pagamentos = Pagamentos.query.all()

    return jsonify({
        "pagamentos": [p.as_dict() for p in pagamentos],
        "total": len(pagamentos)
    })

# buscar pagamento
@app.route('/pagamentos/<int:id>', methods=["GET"])
def buscar_pagamento(id):
    pagamento = Pagamentos.query.get(id)

    if not pagamento:
        return jsonify({"message": "Pagamento não encontrado"}), 404

    return jsonify(pagamento.as_dict())

# deletar pagamento
@app.route('/pagamentos/<int:id>', methods=["DELETE"])
def deletar_pagamento(id):
    pagamento = Pagamentos.query.get(id)

    if not pagamento:
        return jsonify({"message": "Pagamento não encontrado"}), 404

    db.session.delete(pagamento)
    db.session.commit()

    return jsonify({"message": "Pagamento deletado com sucesso!"})
if __name__ == '__main__':
    app.run(debug=True)