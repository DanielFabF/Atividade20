class Aluno:
    def __init__(self, NomeDigitado, NotaDigitada):
        self.nome = NomeDigitado
        self.nota = NotaDigitada
    
    def MostrarNota(self):
        print(f'O aluno {self.nome} tirou a nota {self.nota}')
    
    def Verificar(self):
        if self.nota >= 7:
            print(f'O aluno {self.nome} está aprovado')
        else:
            print(f'O aluno {self.nome} está reprovado')

aluno1 = Aluno(input('Digite o nome do aluno: '), int(input('Digite a nota do aluno: ')))
aluno1.MostrarNota()
aluno1.Verificar()