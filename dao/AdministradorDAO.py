from werkzeug.security import generate_password_hash
from models.Administrador import Administrador


class AdministradorDAO:
    """Guarda os administradores em uma lista na memória RAM (sem banco de dados)."""

    def __init__(self):
        self.administradores = []
        self.proximo_id = 1

    def adicionar(self, nome, usuario, senha):
        admin = Administrador(self.proximo_id, nome, usuario,
                              generate_password_hash(senha))
        self.proximo_id += 1
        self.administradores.append(admin)
        return admin

    def listar(self):
        return list(self.administradores)

    def buscar_por_id(self, id):
        for admin in self.administradores:
            if admin.id == id:
                return admin
        return None

    def buscar_por_usuario(self, usuario):
        for admin in self.administradores:
            if admin.usuario == usuario:
                return admin
        return None

    def alterar(self, id, nome, usuario, senha):
        admin = self.buscar_por_id(id)
        if admin is None:
            return None
        admin.nome = nome
        admin.usuario = usuario
        admin.senha = generate_password_hash(senha)
        return admin

    def apagar(self, id):
        admin = self.buscar_por_id(id)
        if admin is None:
            return False
        self.administradores.remove(admin)
        return True


# instância única, compartilhada pelos endpoints
administrador_dao = AdministradorDAO()
