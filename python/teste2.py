# Leitura das listas de clientes de cada projeto
linha1 = input().strip()
print("Linha 01:",linha1)
linha2 = input().strip()
print("Linha 02:",linha2)

# TODO: Converta cada linha em um conjunto de nomes, garantindo que listas vazias resultem em conjuntos vazios
# Dica: Use split() para separar os nomes e set() para eliminar duplicatas

clientes_projeto1 = set(linha1.split())
print("Linha 01:",clientes_projeto1)
clientes_projeto2 = set(linha2.split())
print("Linha 02:",clientes_projeto2)

# Identificação dos nomes exclusivos usando a operação de diferença simétrica
exclusivos = clientes_projeto1.symmetric_difference(clientes_projeto2)

# Impressão dos nomes exclusivos em ordem alfabética, ou "Nenhum" se não houver
if exclusivos:
    print(' '.join(sorted(exclusivos)))
else:
    print("Nenhum")

lista1 = list(clientes_projeto1)
print(lista1)