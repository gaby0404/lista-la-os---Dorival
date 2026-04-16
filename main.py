"""
#Exercício 1
import math

inicio = int(input("Digite o início: "))
fim = int(input("Digite o fim: "))

if inicio >= fim:
    print("Intervalo inválido!")
else:
    total_primos = 0

    for num in range(inicio, fim + 1):
        if num < 2:
            continue

        primo = True
        for i in range(2, int(math.sqrt(num)) + 1):
            if num % i == 0:
                primo = False
                break

        if primo:
            print(num)
            total_primos += 1

    print("Total de primos:", total_primos)
"""


"""
#Exercício 2
n = int(input("Digite um número positivo: "))

while n <= 0:
    n = int(input("Digite um número positivo: "))

contador = 0
maior = n

while n != 1:
    print(n)

    if n % 2 == 0:
        n = n // 2
    else:
        n = 3 * n + 1

    if n > maior:
        maior = n

    contador += 1

print(1)
print("Iterações:", contador)
print("Maior valor:", maior)
"""


"""
#Exercício 3
senha = "1234"
tentativas = 3
while tentativas > 0:
    chute = input(f"Digite a senha ({tentativas} tentativas restantes):")

    if chute == senha:
        print("Sucesso!")
        break
    else:
        tentativas -= 1
        if tentativas > 0:
            print("Senha incorreta!")
        else:
            print("Acesso bloqueado!")
"""


"""
#Exercício 4
soma = 0
n = 1
termos = 0

while True:
    termo = 1 / n

    if termo < 0.001:
        break

    soma += termo
    termos += 1
    n += 1

print("Soma:", soma)
print("Termos:", termos)
"""


"""
#Exercício 5
import random

numero = random.randint(1, 100)
tentativas = 0

while tentativas < 10:
    chute = int(input("Adivinhe: "))
    tentativas += 1

    diferenca = abs(numero - chute)

    if chute == numero:
        print("Acertou!")
        break
    elif chute > numero:
        print("Muito alto" if diferenca > 20 else "Alto")
    else:
        print("Muito baixo" if diferenca > 20 else "Baixo")

print("Número era:", numero)
print("Tentativas:", tentativas)
"""


"""
#Exercício 6
while True:
    num = int(input("Digite um número (negativo para sair): "))

    if num < 0:
        print("Encerrando...")
        break

    fatorial = 1
    print(f"{num}! = ", end="")

    for i in range(num, 0, -1):
        print(i, end="")
        if i > 1:
            print(" x ", end="")
        fatorial *= i

    print(" =", fatorial)
"""


"""
#Exercício 7
matriz = []
soma = 0
maior = None
pares = 0
diag = 0

for i in range(3):
    linha = []
    for j in range(3):
        valor = int(input(f"Digite o valor [{i}][{j}]: "))
        linha.append(valor)

        soma += valor

        if maior is None or valor > maior:
            maior = valor

        if valor % 2 == 0:
            pares += 1

        if i == j:
            diag += valor

    matriz.append(linha)

print("Soma:", soma)
print("Maior:", maior)
print("Diagonal principal:", diag)
print("Pares:", pares)
"""


"""
#Exercício 8
v1 = v2 = v3 = nulos = 0

while True:
    voto = int(input("Vote (1,2,3 ou 0 para sair): "))

    if voto == 0:
        break
    elif voto == 1:
        v1 += 1
    elif voto == 2:
        v2 += 1
    elif voto == 3:
        v3 += 1
    else:
        nulos += 1

total = v1 + v2 + v3 + nulos

print("Candidato 1:", v1)
print("Candidato 2:", v2)
print("Candidato 3:", v3)
print("Nulos:", nulos)

if total > 0:
    print("Porcentagens:")
    print("1:", (v1/total)*100, "%")
    print("2:", (v2/total)*100, "%")
    print("3:", (v3/total)*100, "%")

if v1 > v2 and v1 > v3:
    print("Vencedor: 1")
elif v2 > v1 and v2 > v3:
    print("Vencedor: 2")
elif v3 > v1 and v3 > v2:
    print("Vencedor: 3")
else:
    print("Empate")
"""


"""
#Exercício 9
num = int(input("Digite um número: "))

soma = 0
divisores = []

for i in range(1, num):
    if num % i == 0:
        soma += i
        divisores.append(i)

print("Divisores:", divisores)

if soma == num:
    print("É perfeito!")
else:
    print("Não é perfeito.")
"""


"""
#Exercício 10
a = 1000
b = 5000
anos = 0

while a <= b:
    a *= 1.03
    b *= 1.015
    anos += 1

print("Anos:", anos)
print("População A:", int(a))
print("População B:", int(b))
"""

"""
#Exercício 11
n = int(input("Digite N: "))

primos = [True] * (n + 1)
primos[0] = primos[1] = False

for i in range(2, int(n**0.5) + 1):
    if primos[i]:
        for j in range(i*i, n+1, i):
            primos[j] = False

lista = []

for i in range(n+1):
    if primos[i]:
        lista.append(i)

print("Primos:", lista)
print("Quantidade:", len(lista))
"""


"""
#Exercício 12
saldo = 1000
historico = []

while True:
    print("\n1-Depositar\n2-Sacar\n3-Ver saldo\n4-Sair")
    op = int(input("Escolha: "))

    if op == 1:
        valor = float(input("Valor: "))
        if valor > 0:
            saldo += valor
            historico.append(f"Depósito: +{valor}")
        else:
            print("Valor inválido")

    elif op == 2:
        valor = int(input("Valor: "))

        if valor > saldo:
            print("Saldo insuficiente")
        elif valor % 2 != 0:
            print("Valor inválido")
        else:
            saldo -= valor
            historico.append(f"Saque: -{valor}")

            notas = [100, 50, 20, 10, 5, 2]

            for nota in notas:
                qtd = valor // nota
                if qtd > 0:
                    print(qtd, "nota(s) de", nota)
                    valor %= nota

    elif op == 3:
        print("Saldo:", saldo)

    elif op == 4:
        print("Saindo...")
        print("Resumo:")
        for h in historico:
            print(h)
        print("Saldo final:", saldo)
        break

    else:
        print("Opção inválida")
"""