#linha1 = [0,1,2,3,2,1,4,4,5,0,5]
nomes = input().strip()
linha1 = set(nomes.split())
print("Linha 01:",linha1)
linha2 = ['111','777','222','111']
print("Linha 02:",linha2)
meu_conjunto = set(linha1)
print("Conjuntnto 01:", meu_conjunto)

meu_conjunto2 = set(linha2)
print("Conjuntnto 02:",meu_conjunto2)
uniao_de_conjunto =  meu_conjunto.union(meu_conjunto2)
interseccao_de_conjunto = meu_conjunto.intersection(meu_conjunto2)
sub_conjunto_exclusivo = meu_conjunto.symmetric_difference(meu_conjunto2)
#linha1 = input().strip()
#conjunto1 = set(linha1)

print("união :",uniao_de_conjunto)
print("intersecção:",interseccao_de_conjunto)
print("sub conjunto exclusivo:",sub_conjunto_exclusivo)

