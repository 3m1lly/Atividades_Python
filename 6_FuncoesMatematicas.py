#-*- coding: utf-8 -*-

import os
import math
import random

#função pra calcular a raiz quadrada
def raiz_quadrada():
   numero=float(input("Digite um número para calcular a raiz quadrada: "))
   if numero <0:
      print("Não é possível calcular a raiz quadrada de um número negativo!")
   else:
      resultado = math.sqrt(numero)
      print ("A raix quadrada de {numero} é {resultado}")
input("Pressione qualquer tecla para continuar. . .")
   


#função pra calcular potência
def potencia():
   base=float(input("Digite a base: "))
   expoente=float(input("Digite o expoente: "))
   resultado= math.pow(base, expoente)
   print(f"{base} elevado a {expoente} é igual a {resultado}" )
input("Pressione qualquer tecla para continuar. . .")



#função pra gerar numero randomico
def numero_aleatorio():
   inicio= int(input("Digite o valor inicial do intervalo: "))
   fim= int(input("Digite o valor final do intervalo: "))
   if inicio > fim:
      print("O valor incial deve ser menor ou igual ao valor final!")
   else:
      numero=random.randint(inicio, fim)
      print("Número aleatorio gerado entre {inicio} e {fim} : {numero}")
input("Pressione qalquer tecla para continuar. . .")
   
#função para os cálculos
 
def calculos():
    
    num1 = float(input("Digite o primeiro número: "))
    num2 = float(input("Digite o segundo número: "))
 
  
    soma = num1 + num2
    subtracao = num1 - num2
    multiplicacao = num1 * num2
 
    
    if num2 != 0:
        divisao = num1 / num2
    else:
        divisao = "Indefinida (divisão por zero)"
 
    potencia = num1 ** num2
 
    
    print("\n=== RESULTADOS ===")
    print(f"Adição: {soma}")
    print(f"Subtração: {subtracao}")
    print(f"Multiplicação: {multiplicacao}")
    print(f"Divisão: {divisao}")
    print(f"Potência: {potencia}")
 


#programa inicial com menu
def main():
   
   while True:
      os.system('cls')
      print("\n=== MENU DE OPERAÇÔES ===")
      print("1 - Raiz Quadrada")
      print("2 - Potência")
      print("3 - Número randômico")
      print("4 - Cálculos")
      print("5- Sair")

      opcao=input("Escolha uma opção: ")

      if opcao == '1':
         raiz_quadrada()
      elif opcao == '2':
         potencia()
      elif opcao == '3':
         numero_aleatorio()
      elif opcao == '4':
         calculos()
      elif opcao == '5':
         print("Saindo do programa. . . Até logo!")
         break
      else:
         print("Opção inválida, tente novamente.")
      






#executa o programa

if__name__="__main__"
main()




      
