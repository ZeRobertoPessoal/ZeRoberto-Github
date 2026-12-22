print("Informe o Valor da Compra")
valor_compra=int(input())
if  not valor_compra>=0:
    print("Valor menor que ZERO!");
elif valor_compra < 50:
    print("Obrigado por comprar conosco!")
elif valor_compra >=50 and valor_compra <=99:
    print("Parabens! Voce ganhou um brinde!")
elif valor_compra >=100 and valor_compra<=199:
    print("Desconto de 10 reais aplicado!")
elif valor_compra >= 200:
    print("Desconto de 25 reais aplicado!50")