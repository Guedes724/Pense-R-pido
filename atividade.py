import time

def calcular_desconto (valor, percentual):
#multiplicando o valor pelo percentual e dividindo por 100
    return valor - (valor * percentual / 100)

def registrar_compra (valor):
# O outro "erro" seria o formato de dato no estilo americano, que poderia causar divida
    data_compra = time.strftime("%d-%m-%y")
    return f"Compra registrada em {data_compra}, valor final: R$ {valor:.2f}"

valor = float(input("Digite o valor da compra: "))
desconto = float(input("Digite o percentual de desconto: "))

valor_com_desconto = calcular_desconto (valor, desconto)
print(registrar_compra (valor_com_desconto))

# O tipo de Manutençao e a corretiva pois corrigido falhas no código6