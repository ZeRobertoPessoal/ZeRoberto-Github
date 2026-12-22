entrada = input()
valor_transacao, taxa_servico, pagamento_minimo = map(int, entrada.split())
valor_final_transacao = valor_transacao - taxa_servico
if valor_final_transacao >= pagamento_minimo:
    print("aprovado")
else:
    print("reprovado")