import math

angulo = float(input('Informe o valor do ângulo: '))

radianos = math.radians(angulo)

seno     = math.sin(radianos)
cosseno  = math.cos(radianos)
tangente = math.tan(radianos)

print('O seno do ângulo de {}° é: {:.3f}' .format(angulo, seno))
print('O cosseno do ângulo de {}° é: {:.3f}' .format(angulo, cosseno))
print('A tangente do ângulo de {}° é {:.3f}: ' .format(angulo, tangente))
