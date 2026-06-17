class Produto:
    def __init__(self,nomeDigitado ,PreçoDigitado, quantidadeEstoque):
        self.nome = nomeDigitado
        self.preco = PreçoDigitado
        self.quantia = quantidadeEstoque
    
    def adicionarEstoque(self):
        quantidade = int(input('Digite a quantidade a ser adicionada: '))
        self.quantia += quantidade

    def vender(self):
        Vendas = int(input('Digite a quantidade a ser vendida: '))
        if self.quantia > Vendas:
            print(f'O preço de venda será: R${self.preco * Vendas}')
            self.quantia -= Vendas
        
        else:
            print('Não é possivel comprar essa quantidade')
    
    def MostrarEstoque(self):
        print(f'O estoque atual é: {self.quantia}')




produto1 = Produto('Celular', 15, 10)
produto1.adicionarEstoque()
produto1.vender()
produto1.MostrarEstoque()

