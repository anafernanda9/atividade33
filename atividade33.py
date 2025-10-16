# Peça o valor que o usuário deseja sacar.
#  O sistema só deve permitir saques múltiplos de 10.
#  Caso contrário, exiba “Valor inválido para saque.” 
# Se o valor for válido, exiba “Saque autorizado.”
valor_desejado=int(input("digite o valor que deseja sacar "))
if valor_desejado % 10 == 0:
    print("valor de saque autorizado ")

else:
    print("valor de saque invalido ")