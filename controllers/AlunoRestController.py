from flask import request
from main import app
from dao.AlunoDAO import aluno_dao


def aluno_dict(a):
    return {"id": a.id, "nome": a.nome, "nota1": a.nota1,
            "nota2": a.nota2, "nota3": a.nota3, "media": round(a.media, 2)}


def ler_aluno(data):
    """Valida o JSON. Devolve (campos, erro)."""
    if data is None:
        return None, "Invalid JSON"
    faltando = [c for c in ["nome", "nota1", "nota2", "nota3"] if c not in data]
    if faltando:
        return None, "Missing required fields: " + ", ".join(faltando)
    try:
        return (data["nome"], float(data["nota1"]),
                float(data["nota2"]), float(data["nota3"])), None
    except (TypeError, ValueError):
        return None, "Notas devem ser numéricas"


@app.route("/api/alunos", methods=["GET"])
def api_alunos_listar():
    """
    Lista todos os alunos
    ---
    tags:
      - Alunos
    responses:
      200:
        description: Lista de alunos
    """
    return [aluno_dict(a) for a in aluno_dao.listar()], 200


@app.route("/api/alunos/<int:id>", methods=["GET"])
def api_alunos_buscar(id):
    """
    Busca um aluno pelo id
    ---
    tags:
      - Alunos
    parameters:
      - in: path
        name: id
        type: integer
        required: true
    responses:
      200:
        description: Aluno encontrado
      404:
        description: Aluno não encontrado
    """
    aluno = aluno_dao.buscar_por_id(id)
    if aluno is None:
        return {"error": "Aluno não encontrado"}, 404
    return aluno_dict(aluno), 200


@app.route("/api/alunos", methods=["POST"])
def api_alunos_criar():
    """
    Cadastra um aluno
    ---
    tags:
      - Alunos
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [nome, nota1, nota2, nota3]
          properties:
            nome:
              type: string
              example: Ana
            nota1:
              type: number
              example: 8
            nota2:
              type: number
              example: 7
            nota3:
              type: number
              example: 9
    responses:
      201:
        description: Aluno criado
      400:
        description: JSON inválido, campos faltando ou notas não numéricas
    """
    campos, erro = ler_aluno(request.get_json(silent=True))
    if erro:
        return {"error": erro}, 400
    return aluno_dict(aluno_dao.adicionar(*campos)), 201


@app.route("/api/alunos/<int:id>", methods=["PUT"])
def api_alunos_alterar(id):
    """
    Altera um aluno
    ---
    tags:
      - Alunos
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
          required: [nome, nota1, nota2, nota3]
          properties:
            nome:
              type: string
              example: Ana Maria
            nota1:
              type: number
              example: 8
            nota2:
              type: number
              example: 7
            nota3:
              type: number
              example: 9
    responses:
      200:
        description: Aluno alterado
      400:
        description: JSON inválido, campos faltando ou notas não numéricas
      404:
        description: Aluno não encontrado
    """
    campos, erro = ler_aluno(request.get_json(silent=True))
    if erro:
        return {"error": erro}, 400
    aluno = aluno_dao.alterar(id, *campos)
    if aluno is None:
        return {"error": "Aluno não encontrado"}, 404
    return aluno_dict(aluno), 200


@app.route("/api/alunos/<int:id>", methods=["DELETE"])
def api_alunos_apagar(id):
    """
    Apaga um aluno
    ---
    tags:
      - Alunos
    parameters:
      - in: path
        name: id
        type: integer
        required: true
    responses:
      204:
        description: Aluno apagado
      404:
        description: Aluno não encontrado
    """
    if not aluno_dao.apagar(id):
        return {"error": "Aluno não encontrado"}, 404
    return "", 204
