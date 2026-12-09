# Resolver a seguinte equação por função:
# f(x) = 3x² - 3

print("Programa para resolver uma Equação por Função")
print("")
def equacao (x):
    return (3 * x ** 2 - 3)

valor = float(input("Digite o valor de x: "))

print(f"O resultado da equação é: {equacao(valor):.2f}")