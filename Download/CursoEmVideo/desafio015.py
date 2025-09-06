aluguel = float(input('Informe a quantidade de dias em que o carro foi alugado: '))
quilometragem = float(input('Informe a quilometragem rodada nesse perído: '))

pagar = (aluguel * 60) + (quilometragem * 0.15)

print("O Total à pagar é: R$ {:.2f}" .format(pagar))
print("O Total pelos dias alugados: {:.2f} " .format(aluguel * 60 ))
print("O Total pelos quilometros rodados: {:.2f}" .format(quilometragem * 0.15))