from flask import request
from main import app
from dao.AdministradorDAO import administrador_dao


def admin_dict(a):
    # a senha (hash) nunca é devolvida
    return {"id": a.id, "nome": a.nome, "usuario": a.usuario}


def ler_admin(data):
    """Valida o JSON. Devolve (campos, erro)."""
    if data is None:
        return None, "Invalid JSON"
    faltando = [c for c in ["nome", "usuario", "senha"] if not data.get(c)]
    if faltando:
        return None, "Missing required fields: " + ", ".join(faltando)
    return (data["nome"], data["usuario"], data["senha"]), None


@app.route("/api/administradores", methods=["GET"])
def api_admins_listar():
    """
    Lista todos os administradores
    ---
    tags:
      - Administradores
    responses:
      200:
        description: Lista de administradores (sem a senha)
    """
    return [admin_dict(a) for a in administrador_dao.listar()], 200


@app.route("/api/administradores/<int:id>", methods=["GET"])
def api_admins_buscar(id):
    """
    Busca um administrador pelo id
    ---
    tags:
      - Administradores
    parameters:
      - in: path
        name: id
        type: integer
        required: true
    responses:
      200:
        description: Administrador encontrado
      404:
        description: Administrador não encontrado
    """
    admin = administrador_dao.buscar_por_id(id)
    if admin is None:
        return {"error": "Administrador não encontrado"}, 404
    return admin_dict(admin), 200


@app.route("/api/administradores", methods=["POST"])
def api_admins_criar():
    """
    Cadastra um administrador
    ---
    tags:
      - Administradores
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [nome, usuario, senha]
          properties:
            nome:
              type: string
              example: Maria
            usuario:
              type: string
              example: maria
            senha:
              type: string
              example: "123"
    responses:
      201:
        description: Administrador criado
      400:
        description: JSON inválido ou campos faltando
      409:
        description: Esse usuário já existe
    """
    campos, erro = ler_admin(request.get_json(silent=True))
    if erro:
        return {"error": erro}, 400
    if administrador_dao.buscar_por_usuario(campos[1]):
        return {"error": "Esse usuário já existe"}, 409
    return admin_dict(administrador_dao.adicionar(*campos)), 201


@app.route("/api/administradores/<int:id>", methods=["PUT"])
def api_admins_alterar(id):
    """
    Altera um administrador
    ---
    tags:
      - Administradores
    parameters:
      - in: path
        name: id
        type: integer
        required: true
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [nome, usuario, senha]
          properties:
            nome:
              type: string
              example: Maria Silva
            usuario:
              type: string
              example: maria
            senha:
              type: string
              example: "456"
    responses:
      200:
        description: Administrador alterado
      400:
        description: JSON inválido ou campos faltando
      404:
        description: Administrador não encontrado
      409:
        description: Esse usuário já existe
    """
    campos, erro = ler_admin(request.get_json(silent=True))
    if erro:
        return {"error": erro}, 400
    existente = administrador_dao.buscar_por_usuario(campos[1])
    if existente and existente.id != id:
        return {"error": "Esse usuário já existe"}, 409
    admin = administrador_dao.alterar(id, *campos)
    if admin is None:
        return {"error": "Administrador não encontrado"}, 404
    return admin_dict(admin), 200


@app.route("/api/administradores/<int:id>", methods=["DELETE"])
def api_admins_apagar(id):
    """
    Apaga um administrador
    ---
    tags:
      - Administradores
    parameters:
      - in: path
        name: id
        type: integer
        required: true
    responses:
      204:
        description: Administrador apagado
      404:
        description: Administrador não encontrado
    """
    if not administrador_dao.apagar(id):
        return {"error": "Administrador não encontrado"}, 404
    return "", 204
