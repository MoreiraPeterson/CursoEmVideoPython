numero = int(input('Informe um número: '))

unidade = len(str(numero))
dezena  = (numero % 100) // 10
centena = (numero %1000) // 100
milhar  = numero // 1000

print('Unidades: {} Dezenas: {} Centenas: {} Milhar: {}' .format(unidade, dezena, centena, milhar))

numero2   = input('Informe um segundo número: ')
digitos   =  list(numero2)

unidade2  = digitos[-1] if len(digitos) >= 1 else '0'
dezena2   = digitos[-2] if len(digitos) >= 2 else '0'
centena2  = digitos[-3] if len(digitos) >= 3 else '0'
milhar2   = digitos[-4] if len(digitos) >= 4 else '0'

print('Unidades do Segundo número: {}' .format(unidade2))
print('Dezenas do Segundo número: {}' .format(dezena2))
print('Centenas do Segundo número: {}' .format(centena2))
print('Milhares do Segundo número: {}' .format(milhar2))