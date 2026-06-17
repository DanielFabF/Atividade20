class Carro:
    def __init__(self, marcaDigitada, modeloDigitado, velocidadeInicial):
        self.marca = marcaDigitada
        self.modelo = modeloDigitado
        self.velocidade = velocidadeInicial

    def acelerar(self):
        self.velocidade += 10
    
    def frear(self):
        self.velocidade = 0

    def Velocimetro(self):
        print(f'A velocidade é {self.velocidade}')

carro1 = Carro('Toyota', 'Corolla', 50)
carro1.Velocimetro()
carro1.acelerar()
carro1.Velocimetro()
carro1.acelerar()
carro1.Velocimetro()
carro1.frear()
carro1.Velocimetro()