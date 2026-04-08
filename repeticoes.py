
# ESTRUTURAS DE REPETIÇÃO

# Também conhecidas como loops. Um bloco de código pode ser executado várias vezes, até uma condição ser atingida.

# Principais: FOR e WHILE

# for -> quando temos uma noção de quandidade de vezes e de quantas vamos repetir


# ESTRTURA DO FOR:
# for INDICE in SEQUENCIA_DE_VALORES:
     #comando_1
     #comando_2

# range() -> retorna uma sequencia de valore dentro de uma faixa.
# EX: range(1,6) retorna [1,2,3,4,5] -> EXCLUI O ULTIMO NUMERO DA LISTA SOLICITADA



# while -> quando queremos retir ate que  uam condição nao seja mais satisfeita.

# ESTRTURA DO WHILE:

# while CONDICAO:
        #comando_1
        #comando_2
        #comando_3

# OSB: É fundamental que, dentro do bloco de código de uma estrutura while, algo possa causar uma mudança na condição, para que ela deixe de ser verdadeira em algum momento.


########################### ESTRUTURA FOR ###############################


# somatorio = 0
# for indice in range (1,6):
#     print(f"Executando pela {indice}a vez")
#     # somatorio = somatorio + indice
#     # somatorio += indice # sinal += no python é acumular

# print(f"Somatorio dos numeros: {somatorio}")
# print("Acabou o loop")


########################### ESTRUTURA WHILE ###############################


# senha = input("Digite a senha: ")

# while senha != 'cdc2025':
#     print("Senha incorreta, tente novamente")
#     senha = input("Informe a senha: ")


# print("Senha correta. Fim do While")




########################### EXERCICIOS ##############################

# EXERCICIO 1

# Monte um programa que peça, um de cada vez, vários números para o usuário até ele digite zero. Ao fim, mostre a soma de todos esses números que ele digitou.


# numero_lido = int(input("Digite um numero: "))
# somatorio = 0

# while numero_lido != 0:
#     somatorio += numero_lido
#     numero_lido = int(input("Mais um número: "))

# print(f"Somatório dos números: {somatorio}")    


# EXERCICIO 2

# Monte um programa que, para um determinado número informado pelo usuário (limite), exiba o produtório dos números de 1 até esse limite.

# limite = int(input("Digite o limite: "))
# produtorio = 1

# for i in range(1, limite + 1):
#     produtorio = produtorio * i


# print(f"Resultado do produtório: {produtorio}")   


# EXERCICIO 3

# Monte um programa que, para um determinado número informado pelo usuário (limite), exiba o dobro de cada número de 1 até esse limite.

# limite = int(input("Digite o limite: "))

# for i in range(1, limite +1):
#     print(f"Dobro de {i}: {i * 2}")