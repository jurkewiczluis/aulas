# Aritiméeticos - usados para fazer cálculos matemáticos.
# Relacionais - usados para comparar valores.
# Lógicos - usados para combinar condições, normalmente booleanas.


############### - Aritiméeticos - usados para fazer cálculos matemáticos.


# x = 10
# y = 3

# print(x + y) # SOMA
# print(x - y) # SUBTRAÇÃO
# print(x * y) # MULTIPLICAÇÃO
# print(x / y) # DIVISÃO COMUM

# print(x ** y)  # POTENCIAÇÃO (10 ELEVADO 3)
# print(x // y) # DIVISÃO INTEIRA
# print(x % y) # PERCENTUAL SIGNIFICA RESTO DA DIVIÇÃO

# PRA SABER SE UM NUMERO É IMPAR OU PAR É SÓ DIVIDIR ELE POR 2 E AVALIAR SE ELE TEM O RESTO PQ SE ELE DER UM RESTO 1 SIGNIFICA QUE ELE É UM NUMERO IMPAR.



######################### DECIMAIS ####################


# a = 0.1
# b = 0.2

# resultado = a + b

# print(a + b)
# print(round(resultado, 1))

#função ROUND significa arrendondamento ( pra arrendondar valores decimais por exemplo)

######################### DECIMAIS + INTEIROS ####################

a = 10
b = 2.5

resultado = a + b

print(resultado)


# DICA - O python vai dar preferencia sempre pra float na soma de um numero inteiro e um decimal. Ou seja a soma de 10 (inteiro) + 2.5 (decimal) = RESULTA EM 12.5 no terminal. Retorna o resultado ja em float



############## - Relacionais - usados para comparar valores.

# a = 10
# b = 11

# print(a == b) # OPERADOR DE COMPARAÇÃO DETERMINADOS DADOS 

# print(a == 10) # NO TERMINAL VAI TRAZER TRUE PQ a é = 10

# a = 10
# b = 11

# print(a == b) # SE É IGUAL
# print(a != b) # SE É DIFERENTE
# print(a > b) # MAIOR QUE
# print(a < b) # MENOR QUE 
# print(a >= b) # MAIOR OU IGUAL
# print (a <= b) # MENOR OU IGUAL



############## - Lógicos - usados para combinar condições, normalmente booleanas.


a = True
b = False

print(a and b) # QUANDO FOR FAZER UMA OPERAÇÃO DO TIPO and, todos os valores envolvidos nessa operação precisam ser verdadeiro, pro resultado dessa operação de and ser verdadeira. ENTAO A E B não poderia usar and pois b retorna false ( no terminal retorna false)

print(a or b) # OU SIGNIFICA que uma das operações precisa ser verdadeiro, pra retornar verdadeiro. No exemplo acima o terminal retonaria True, pois o valor de a é True.

print(not a) # INVERTE OS VALORES Quando usando o not estamos negando algo então no terminal vai retornar ao contrario, False!
print(not b) #INVERTE OS VALORES Quando usando o not estamos negando algo então no terminal vai retornar ao contrario, Verdadeiro!