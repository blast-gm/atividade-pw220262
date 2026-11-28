from models.Aluno import Aluno


class AlunoDAO:
    """Guarda os alunos em uma lista na memória RAM (sem banco de dados)."""

    def __init__(self):
        self.alunos = []
        self.proximo_id = 1

    def adicionar(self, nome, nota1, nota2, nota3):
        aluno = Aluno(self.proximo_id, nome, nota1, nota2, nota3)
        self.proximo_id += 1
        self.alunos.append(aluno)
        return aluno

    def listar(self):
        return list(self.alunos)

    def buscar_por_id(self, id):
        for aluno in self.alunos:
            if aluno.id == id:
                return aluno
        return None

    def alterar(self, id, nome, nota1, nota2, nota3):
        aluno = self.buscar_por_id(id)
        if aluno is None:
            return None
        aluno.nome = nome
        aluno.nota1 = nota1
        aluno.nota2 = nota2
        aluno.nota3 = nota3
        return aluno

    def apagar(self, id):
        aluno = self.buscar_por_id(id)
        if aluno is None:
            return False
        self.alunos.remove(aluno)
        return True


# instância única, compartilhada pelos endpoints
aluno_dao = AlunoDAO()
