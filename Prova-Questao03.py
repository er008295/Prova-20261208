# Apresentar 12 números em uma lista, ordenando em ordem crescente;
# Apresentar na tela os números da lista, EXCETO o 1º e o ÚLTIMO valor

print("Programa para apresentar os 10 números do centro, em uma lista 12 números")
print("")

numeros = []
for i in range (12):
    numero = float(input("Entre com um número: "))
    numeros.append(numero)
menor = min(numeros)
maior = max(numeros)
ordem = numeros.sort

nm = numero - (max(numeros) - min(numeros))
print("Os números do meio são: {nm}")