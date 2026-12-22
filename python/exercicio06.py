def formatar_nome(nome):
    # Retorna o nome com a primeira letra de cada palavra em maiúsculo
    return ' '.join(palavra.capitalize() for palavra in nome.strip().split())

def validar_email(email):
    validar = False
    # TODO: Verifique se o e-mail contém exatamente um '@' e pelo menos um '.' após o '@'
    # Dica: Use métodos de string para contar e dividir.
    
    indice_tem_arroba = email.find("@")
    print(indice_tem_arroba)

    if indice_tem_arroba > -1:
            print("tem arroba")

            recorte_de_email = email[indice_tem_arroba + 1:]
            print("RECORTE:",recorte_de_email)  # Saída: ramação

            for i in range(len(recorte_de_email)):
                print(f"Índice {i}: {recorte_de_email[i]}")
                if recorte_de_email[i] =="@":
                    print("Encotrado novo @ antes de encontrar o . ponto")
                    validar = False
                    break
                else:
                    if recorte_de_email[i] ==".":
                        print("Encotrado o . ponto")
                        validar = True
    else:
        print("Não tem arroba")
        validar = False
    return validar
    

def processar_cadastro(entrada):
    # Divide a entrada em nome e email
    if ', ' not in entrada:
        return 'Entrada inválida - ERRO'
    nome, email = entrada.split(', ', 1)
    nome_formatado = formatar_nome(nome)
    
    if validar_email(email):
        return f"{nome_formatado} - OK"
    else:
        return f"{nome_formatado} - ERRO"

# Entrada padrão
entrada = input()
print(processar_cadastro(entrada))