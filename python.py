# aula de operadores
import math
# o import é para poder usar alguns outros operadores que não tem formula facil

print("Calculadora")
print("Seja Bem vindo a calculadora made im china")
print("caso a operação escolhida seja raiz quadrada e etc só usará o primeiro numero")
print("se a escolha for porcentagem (%) o 1º numero será o valor e o 2º o percentual requerido ")

num1 = float(input("Escreva o 1º numero:"))
num2 = float(input("Escreva o 2º numero:"))
print("agora escolha qual operação deseja fazer:")

operacao = input("Digite a operação (soma(+),subtração(-),multplicação(*),divisão(/),porcentagem(%),raiz quadrada(raiz), potenciação(²)):")

if operacao == "+":

    resultado = num1 + num2
    print(f"resultado de {num1} + {num2} é: {resultado}")

elif operacao == "-":
    resultado = num1 - num2
    print(f"resultado de {num1} - {num2} é: {resultado}")

elif operacao == "*":

    resultado = num1 * num2
    print(f"resultado de {num1} * {num2} é: {resultado}")

elif operacao == "/":

    resultado = num1 / num2
    print(f"resultado de {num1} / {num2} é: {resultado}")


elif operacao == "%":
    resultado = (num2 * num1) / 100
    print(f" o resultado da porcentagem de {num1} % {num2} é: {resultado}")

elif operacao == "raiz":
    resultado = math.sqrt(num1)
    print(f"resultado da raiz de {num1} é: {resultado}")

elif operacao == "²":
    resultado = num1 ** num2
    print(f"resultado da potenciação da base {num1} elevado ao expoente {num2} é: {resultado}")


if operacao != "+,-,*,/,%,raiz,²":
    print("escreva uma operação que estaja descrita nas opções")

