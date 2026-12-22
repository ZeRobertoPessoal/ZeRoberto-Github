class ContaBancaria:
    # Construtor com Atributos de Instância
    def __init__(self, nome, idade,saldo=0):
        self.nome = nome
        self.idade = idade
        self.__saldo = saldo
    def depositar_na_conta(self,valor):
        self.__saldo += valor
    def saldo_total(self):
        return self.__saldo
    
# Instanciando dois objetos distintos

c1 = ContaBancaria("jose",40, 100)
c2 = ContaBancaria("katia",30)

print (c1.nome)
print (c2.nome)
c1.depositar_na_conta(200)
c2.depositar_na_conta(200)
print (c1.nome, c1.saldo_total())
print (c2.nome, c2.saldo_total())

class Foo: 
    def hello(self): 
        print(self.__class__.__name__.lower()) 
class Bar(Foo): 
    def hello(self):
        return super().hello()
bar = Bar() 
bar.hello()