# 📦 Lista para guardar os materiais
lista_materiais = []

# 📝 Função para cadastrar
def cadastramateriais(nome, codigo, unidade, quantidade):
    tupla = (nome, codigo, unidade, quantidade)
    lista_materiais.append(tupla)
    return lista_materiais

# 🔍 Função para consultar
def consultarmateriais(codigo):
    for material in lista_materiais:
        if material[1] == codigo:
            return material
    return "Material não encontrado!"

# 🆕 Cadastrando os materiais
cadastramateriais('Borracha', 1, 'un', 500)
cadastramateriais('Tesoura', 2, 'un', 200)

# 🖨️ Mostra a lista completa
print("Lista completa:", lista_materiais)

# 💬 Pergunta ao usuário qual código ele quer procurar
codigo_usuario = input("Digite o código do material que deseja consultar: ")

# 🔄 Converte a resposta para número
codigo_usuario = int(codigo_usuario)

# 🔍 Faz a busca
resultado = consultarmateriais(codigo_usuario)

# 🖨️ Mostra o resultado
print("➡️", resultado)
