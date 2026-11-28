from flask import request
from main import app, Session
from models import Aluno
from controllers.AuthController import token_obrigatorio


def aluno_dict(a):
    return {"id": a.id, "nome": a.nome, "nota1": a.nota1,
            "nota2": a.nota2, "nota3": a.nota3, "media": round(a.media, 2)}


@app.route("/v1/alunos", methods=["GET"])
@token_obrigatorio
def alunos_all():
    """
    Lista os alunos do banco (exige token)
    ---
    tags:
      - Alunos (JWT)
    security:
      - Bearer: []
    responses:
      200:
        description: Lista de alunos
      401:
        description: Token não informado, inválido ou expirado
    """
    alunos = Session().query(Aluno.Aluno).all()
    return [aluno_dict(a) for a in alunos], 200


@app.route("/v1/alunos", methods=["POST"])
@token_obrigatorio
def alunos_create():
    """
    Cadastra um aluno no banco (exige token)
    ---
    tags:
      - Alunos (JWT)
    security:
      - Bearer: []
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
        description: JSON inválido ou campos faltando
      401:
        description: Token não informado, inválido ou expirado
    """
    data = request.get_json(silent=True)
    if data is None:
        return {"error": "Invalid JSON"}, 400
    faltando = [c for c in ["nome", "nota1", "nota2", "nota3"] if c not in data]
    if faltando:
        return {"error": "Missing required fields: " + ", ".join(faltando)}, 400
    try:
        aluno = Aluno.Aluno(None, data["nome"], float(data["nota1"]),
                            float(data["nota2"]), float(data["nota3"]))
    except (TypeError, ValueError):
        return {"error": "Notas devem ser numéricas"}, 400
    session = Session()
    session.add(aluno)
    session.commit()
    return aluno_dict(aluno), 201
