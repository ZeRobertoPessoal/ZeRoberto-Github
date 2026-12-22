#Classe Cliente 
    # Atributos da instância
        # nome
        # email
        # saldo # Não Negativo

class cliente:
    # Construtor com atributo de instãncia
    def __init__(self,nome,email,saldo):
        self.mome = nome
        self.email = email
        self.saldo = saldo
    def  meuCliente(self):
        return f"Cleinte: {self.mome} Saldo: {self.saldo}"
    def clinteVip(self):
        return f"Cliente VIP" if self.saldo>=1000 else f"Cliente Regular"
        
# Entrada de informações

nome = input()
email = input()
saldo = int(input())
c1 = cliente(nome,email,saldo)
#c1 = cliente("jose","jrcd@",190)
print(c1.meuCliente())
print (c1.clinteVip())
