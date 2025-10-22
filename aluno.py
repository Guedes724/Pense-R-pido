class aluno():
    def __init__(self, nome, matricula, curso, nota1, nota2):
        self.nome = nome
        self.matricula = matricula
        self.curso = curso
        self.nota1 = nota1
        self.nota2 = nota2
def calcular_media(nota1, nota2):
    nota1+nota2/2
def verificar(calcular_media):
    if calcular_media >= 7:
        print("Aprovado!")
    else:
        print("Reprovado!")
def exibir(nome, matricula, curso, calcular_media, verificar):
    print(nome,matricula, curso, calcular_media, verificar)
nome = str(input("Digite o nome do aluno:"))
matricula = int(input("Digite a matricula do aluno:"))
curso = str(input("Digite o nome do curso:"))
nota1 = int(input("Digite a nota1:"))
nota2 = int(input("Digite a nota2:"))
