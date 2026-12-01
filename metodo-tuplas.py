tuple = (1,2,50,82,15,4,8,)
print(tuple.index(1))
print(tuple.count(5))
#`.index(x)`Diz **em qual posição** está o valorDeu 0 porque 1 está na posição 0`.
# count(x)`Conta **quantas vezes** o valor apareceDeu 0 porque o número 5 não aparece nenhuma vez

frutas = ("maçã", "banana", "uva")
print(len(frutas))   # → 3 (tem 3 frutas)

numeros = (10, 20)
print(len(numeros))  # → 2 (só 2 números)

vazia = ()
print(len(vazia))    # → 0 (nada dentro!)


produtos = {"arroz": 20, "feijão": 15, "macarrão": 8}

pares = produtos.items()
print(pares)

#✅ Exemplo 3 — Os dois ao mesmo tempo (adicionar + atualizar)
loja = {"arroz": 20, "feijão": 15}
atualizacoes = {"feijão": 18, "macarrão": 8}

loja.update(atualizacoes)

print(loja)
#- ✅ Se a chave **não existe** → adiciona
# ✅ Se a chave **já existe** → troca o valor pelo mais novo