altura = float(input('Informe a altura da parede: '))
largura = float(input('Informe a largura da parede: '))

tinta = 2
area = altura * largura

print('Serão necessárias {} latas de tinta para pintar este comodo!' .format(area/tinta))