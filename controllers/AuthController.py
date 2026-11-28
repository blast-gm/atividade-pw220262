import datetime
from functools import wraps
import jwt
from flask import render_template, request
from werkzeug.security import check_password_hash
from main import app, Session
from models import Administrador


def buscar_administrador(usuario, senha):
    """Procura o administrador pelo usuário e senha. Devolve o objeto ou None."""
    session = Session()
    admin = session.query(Administrador.Administrador).filter_by(usuario=usuario).first()
    if admin and check_password_hash(admin.senha, senha):
        return admin
    return None


def gerar_token(admin):
    """Gera um token JWT (válido por 1 hora) com os dados do usuário."""
    dados = {
        "id": admin.id,
        "usuario": admin.usuario,
        "nome": admin.nome,
        "exp": datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=1),
    }
    return jwt.encode(dados, app.config["JWT_SECRET"], algorithm="HS256")


def token_obrigatorio(f):
    """Lê o token do cabeçalho 'Authorization' e valida a sessão antes da rota."""
    @wraps(f)
    def verificar(*args, **kwargs):
        cabecalho = request.headers.get("Authorization", "")
        token = cabecalho.replace("Bearer ", "", 1).strip()
        if not token:
            return {"error": "Token não informado"}, 401
        try:
            jwt.decode(token, app.config["JWT_SECRET"], algorithms=["HS256"])
        except jwt.ExpiredSignatureError:
            return {"error": "Token expirado"}, 401
        except jwt.InvalidTokenError:
            return {"error": "Token inválido"}, 401
        return f(*args, **kwargs)
    return verificar


@app.route("/login", methods=["GET"])
def login_form():
    return render_template("login.html")


@app.route("/v1/login", methods=["POST"])
def login_api():
    """
    Faz login e devolve um token JWT
    ---
    tags:
      - Login
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          required: [usuario, senha]
          properties:
            usuario:
              type: string
              example: admin
            senha:
              type: string
              example: admin
    responses:
      200:
        description: Token gerado
        schema:
          type: object
          properties:
            token:
              type: string
      400:
        description: Usuário ou senha não informados
      401:
        description: Usuário ou senha inválidos
    """
    data = request.get_json(silent=True)
    if not data or not data.get("usuario") or not data.get("senha"):
        return {"error": "Informe usuario e senha"}, 400
    admin = buscar_administrador(data["usuario"], data["senha"])
    if not admin:
        return {"error": "Usuário ou senha inválidos"}, 401
    return {"token": gerar_token(admin)}, 200
