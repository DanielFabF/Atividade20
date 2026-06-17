class Celular:
    def __init__(self, MarcaDigitada, ModeloDigitado, bateriaDigitada):
        self.marca = MarcaDigitada
        self.modelo = ModeloDigitado
        self.bateria = bateriaDigitada

    def Carregar(self):
        if self.bateria <= 90:
            self.bateria += 10
        else:
            self.bateria = 100
    
    def Ligar(self):
        if self.bateria >= 10:
            self.bateria = 0
        else:
            self.bateria -= 10


celular1 = Celular('Samsung', 'J5', 100)
celular1.Ligar()
celular1.Ligar()
celular1.carregar()
