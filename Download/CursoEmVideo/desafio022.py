nomecompleto = input('Informe seu nome completo: ')
sem_espaco   = nomecompleto.replace(" ","")
divide_nome  = nomecompleto.split()

#Escreve o nome completo em letras maiúsculas.
print(nomecompleto.upper())

#Escreve o nome completo em letras minúsculas.
print(nomecompleto.lower())

#Quantas letras tem sem contar os espaços.
print(len(sem_espaco))

#Quatas letras tem o primeiro nome.
print("O primeiro ({}) nome tem: {} letras" .format(divide_nome[0], len(divide_nome[0])))

print("O último nome ({}) tem: {} letras" .format(divide_nome[-1], len(divide_nome[-1])))