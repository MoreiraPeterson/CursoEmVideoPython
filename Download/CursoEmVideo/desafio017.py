import math

catetoOposto    = float(input('Informe o comprimento do Cateto Oposto do triângulo: '))
catetoAdjacente = float(input('Informe o comprimento do Cateto Adjacente do triângulo: '))

hipotenusa = math.sqrt(catetoOposto**2 + catetoAdjacente**2)

print('O comprimento da hipotenusa: {}' .format(hipotenusa))

