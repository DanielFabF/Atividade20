class Conta:
    def __init__(self, titularDigitado, SaldoDigitado):
        self.titular = titularDigitado
        self.saldo = SaldoDigitado

    def depositar(self, valor):
        self.saldo += valor
    
    def sacar(self, valor):
        if self.saldo >= valor:
            self.saldo = self.saldo - valor
        else:
            print('Valor não disponivel para saque')
    
    def saldoAtual(self):
        print(f'Seu saldo é {self.saldo}')


conta1 = Conta('Daniel', 500)
conta1.saldoAtual()
conta1.depositar(200)
conta1.saldoAtual()
conta1.sacar(500)
conta1.saldoAtual()
conta1.depositar(50)
conta1.saldoAtual()
conta1.sacar(1000)
