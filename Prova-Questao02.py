# Valor da compra muda conforme o meio de pagamento utilizado

# Pagamento à vista em dinheiro ou Pix: conceda 10% de desconto
# Pagamento à vista no cartão: conceda 5% de desconto
# Pagamento parcelado em até 3 vezes: sem alteração de valor
# Pagamento parcelado em 4 vezes ou mais: acréscimo de 15%

print("Programa para determinar o valor final da compra conforme a forma de pagamento")
print("")
valor_compra = float(input("Digite o valor da compra: R$ "))
pagamento = int(input("Forma de pagamento (1 = Dinheiro/Pix, 2 = Cartão, 3 = Parcelado até 3X, 4 = Pacelado 4X+: "))

if pagamento == 1:
    valor_final = valor_compra * 0.90
elif pagamento == 2:
    valor_final = valor_compra * 0.95
elif pagamento == 3:
    valor_final = valor_compra
else:
    valor_final = valor_compra * 1.15

print("Valor final a pagar: R$", round(valor_final, 2))