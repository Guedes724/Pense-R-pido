produtos = []

prod = int(input("quantos produtos serão cadatrados"))
for i in range(prod):
    nome = str(input("Nome do Produto:"))
    quant = int(input("Quantidade em Estoque:"))
    produtos.append(nome)
    produtos.append(quant)
for j in produtos:
    print(j)