frase = 'Curso em video Python.'
print(frase)
print(frase[3])
print(frase[3:10])
print(frase[:14])
print(frase[10:])
print(frase[3:16])
print(frase[3:16:2])



print("""Nessa aula, vamos aprender operações com String no Python. 
As principais operações que vamos aprender são o Fatiamento de String, 
Análise com len(), count(), find(), transformações com 
replace(), upper(), lower(), capitalize(), title(), strip(), junção com join().""")

print(frase.count('o'))
print(frase.upper())

print(frase.replace('Curso', "Aula"))

frase = frase.replace('Curso', 'Iron Maiden')
print(frase)
