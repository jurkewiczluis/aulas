# idade = int(input("Informe sua idade: "))

# if idade >= 18:
#     print("Já pode tirar CNH")
#     print("Dirija com cuidado!")
# else:
#     print("Ainda não pode tirar CNH.")
#     print("Volte quando estiver no mês do seu aniversario de 18 anos!")

# print("Fim do programa.")    



# EXEMPLO DOIS

# media = float(input(f"Média do aluno: "))

# if media >= 7.0:
#     print("Passou Direto")
# elif (media >= 4.0) and (media < 7.0):
#     print("Você esta de recuperação, estude mais...")

#     nota_rec = float(input("Insira nota de recuperação: "))

#     if nota_rec >= 7.0:
#         print("Passou na recuperação")
#     else:
#         print("Rerovou nao recuperação.")    
# else:
#     print("Reprovado!")


# ########### Exercicios

# Exercicio 1

# Peça ao usuario para digitar a temperatura atual em Celsius. Se for maior ou igual a 30, exiba "esta muito quente!". Se estiver acima ou igual a 20 e abaixo de 30, exiba "está agradável! Se estiver abaixo de 20 exiba "está muito frio".

# temp = float(input("Quantos Graus Celcius esta agora? "))

# if temp >= 30:
#     print("Está muito quente!")
# elif (temp >= 20) and (temp < 30):
#     print("Está agradavel")
# else:
#     print("Está muito frio!!")

# EXERCICIO 2

# Peça para um usuario digitar a idade de uma pessoa. Com base nessa idade, informe o valor da tarifa de transporte que terá que ser paga. Se a idade for menor de 6 anos, tarifa sera gratuita. Se for acima ou igual a 6 anos e abaixo de 18 anos, meia tarifa (5 reais). Se for a partir de 18 e abaixo de 60 anos, tarifa inteira (10 reais). Se for idoso (acima de 60 anos), tarifa gratuita.


# idade = int(input("Informe a idade: "))

# if idade < 6:
#     tarifa = 0
# elif (idade >=6 ) and (idade < 18):
#     tarifa = 5.00
# elif (idade >= 18)and (idade < 60):
#     tarifa = 10.00
# else:
#     tarifa = 0.00

# print(f"Valor da tarifa: {tarifa}")


# EXERCICIO 3

# Peça ao usuário para digitar um username e uma senha. Considere que o usuário correto é "admin" e que a senha correta é "python2025". Se as credenciais estiverem corretas, exiba "login bem sucedido!". Do contrário, exiba que as credenciais estão incorretas.


username_correto = "admin"
senha_correta = "python20"

username_entrada = input("usarname: ")
senha_entrada = input("Senha: ")

if (username_entrada == username_correto) and (senha_entrada == senha_correta):
    print("Login bem sucedido!")
else:
    print("Credenciais invalidas!")