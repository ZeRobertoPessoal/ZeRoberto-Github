n = int(input())

# Dicionário para armazenar o acervo: título -> código
acervo = {}

# Leitura dos pares título-código
for _ in range(n):
    linha = input().strip()
    print(linha)
    chave = linha[0].split()
    print(chave)
    valor = linha[1].split()
    print(valor)
    acervo.setdefault(chave,valor)
    print(acervo)
    
 #   livro1 = linha
 #   print(livro1)
 #   livro2 = tuple(linha)
 #   print(livro2)
#acervo.setdefault(livro1)
#print(acervo)
    
    # TODO: Separe o título e o código da linha e adicione ao dicionário 'acervo'
    # Dica: Use split() para separar e atribua corretamente no dicionário

# Leitura do título a ser consultado
consulta = input().strip()


# Busca pelo título no acervo e impressão do resultado
if consulta in acervo:
    print(acervo[consulta])
else:
    print("Livro nao encontrado")