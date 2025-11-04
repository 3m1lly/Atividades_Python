#-*- coding: utf-8 -*-
import os

while True:
    os.system("cls")
    numero1= float(input("Digite o primeiro número: "))
    numero2= float(input("Digite o segundo número: "))

    resultado = numero1 * numero2

    print(f"\nO resultado da multiplicação de {numero1} x {numero2} é = {resultado}")

    continuar = input("Deseja fazer outro cálculo? (s/n): ").strip().lower()

    if continuar != 's':
      print("\nPrograma encerrado. Até logo!")
      
      break

print("-" * 40)

