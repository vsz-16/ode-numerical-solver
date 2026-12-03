import numpy as np
import matplotlib as plt
import sympy as sp
# Chama o que eu preciso suar
from sympy.parsing.sympy_parser import parse_expr, standard_transformations, implicit_multiplication_application, convert_xor

def Entrada():
    f = input("Digite a função f(x, y):\n")
    x0 = float(input("Digite o valor inicial do intervalo:\n"))
    xf = float(input("Digite o valor final do intervalo:\n"))
    m = int(input("Digite o número de subintervalos:\n"))
    y0 = float(input("Digite o valor do y(0):\n"))

    regras = standard_transformations + (implicit_multiplication_application, convert_xor)
    expressao = parse_expr(f, transformations=regras) #le a string e aplica as regras
    funcao = sp.lambdify(('x, y'), expressao, 'numpy')

    return funcao, x0, xf, m, y0

def Euler(funcao, x0, xf, m, y0):
    h = (xf - x0)/m #Calcula o passo
    #Criando o que vai ser a "tabela"
    X = np.zeros(m+1)
    Y = np.zeros(m+1)
    #Valores iniciais
    X[0] = x0
    Y[0] = y0

    for i in range(m):
        Y[i + 1] = Y[i] + (h*funcao(X[i], Y[i]))
        X[i + 1] = X[i] + h

    # Parte de imprimir a tabela
    print("\ni   | xi    | yi")
    print("-" * 26)
    for i in range(m+1):
        print(f"{i:<3} | {X[i]:<6.4f} | {Y[i]:<10.6f}")

def RK2(funcao, x0, xf, m, y0):
    h = (xf - x0)/m #Calcula o passo
    #Criando o que vai ser a "tabela"
    X = np.zeros(m+1)
    Y = np.zeros(m+1)
    #Valores iniciais
    X[0] = x0
    Y[0] = y0

    for i in range(m):
        #Calculando os K's
        k1 = funcao(X[i], Y[i])
        k2 = funcao(X[i] + h, Y[i] + h*k1)

        Y[i+1] = Y[i] + (k1 + k2)*h/2 #Conta do RK2 
        X[i+1] = X[i] + h #Atualiza o X

    print("\ni   | xi    | yi")
    print("-" * 26)
    for i in range(m+1):
        print(f"{i:<3} | {X[i]:<6.4f} | {Y[i]:<10.6f}")

def RK3(funcao, x0, xf, m, y0):
    h = (xf - x0)/m #Calcula o passo
    #Criando o que vai ser a "tabela"
    X = np.zeros(m+1)
    Y = np.zeros(m+1)
    #Valores iniciais
    X[0] = x0
    Y[0] = y0

    for i in range(m):
        k1 = funcao(X[i], Y[i])
        k2 = funcao(X[i] + h, Y[i] + h*k1)
        k3 = funcao(X[i] + h, Y[i] - h*k1 + 2*h*k2)

        Y[i+1] = Y[i] + (k1 + 4*k2 + k3)*h/6 #Conta do RK3
        X[i+1] = X[i] + h #Atualiza o X
    
    print("\ni   | xi    | yi")
    print("-" * 26)
    for i in range(m+1):
        print(f"{i:<3} | {X[i]:<6.4f} | {Y[i]:<10.6f}")

def RK4(funcao, x0, xf, m, y0):
    h = (xf - x0)/m #Calcula o passo
    #Criando o que vai ser a "tabela"
    X = np.zeros(m+1)
    Y = np.zeros(m+1)
    #Valores iniciais
    X[0] = x0
    Y[0] = y0

    for i in range(m):
        k1 = funcao(X[i], Y[i])
        k2 = funcao(X[i] + h/2, Y[i] + k1*h/2)
        k3 = funcao(X[i] + h/2, Y[i] + k2*h/2)
        k4 = funcao(X[i] + h, Y[i] + h*k3)

        Y[i+1] = Y[i] + (k1 + 2*k2 + 2*k3 + k4)*h/6 #Conta do RK4
        X[i+1] = X[i] + h #Atualiza o X
        
    print("\ni   | xi    | yi")
    print("-" * 26)
    for i in range(m+1):
        print(f"{i:<3} | {X[i]:<6.4f} | {Y[i]:<10.6f}")
    
    
def main():
    funcao, x0, xf, m, y0 = Entrada()
    while True:
        print("\n" + "="*35)
        print(" Métodos numéricos para EDO's")
        print("="*35)
        print("1. Método de Euler")
        print("2. Runge Kutta ordem 2")
        print("3. Runge Kutta ordem 3")
        print("4. Runge Kutta ordem 4")
        print("5. Nova entrada")
        print("0. Para encerrar")
        op = int(input("Digite o número correnspondente a opção que quer escolher: "))

        if op == 1:
            Euler(funcao, x0, xf, m, y0) # Poderia usar o * para receber os valores retornados pela função de entrada direto na função. Se chama operador de desempacotamento, evita aquelas variáveis de transferência
        elif op == 2:
            RK2(funcao, x0, xf, m, y0)
        elif op == 3:
            RK3(funcao, x0, xf, m, y0)
        elif op == 4:
            RK4(funcao, x0, xf, m, y0)
        elif op == 5:
            funcao, x0, xf, m, y0 = Entrada()
        elif op == 0:
            print("Encerrando o programa...")
            break
        else:
            print("\nOpção inválida! \nDigite um número de 0 a 5.")

main()