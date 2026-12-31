"""Ejemplo de la red recurrente (cap 2): estado y gradiente con un solo numero."""
import math

wh, wx = 0.5, 1.0
h, estados = 0.0, []
for x in (1, 0, 0):
    h = math.tanh(wh * h + wx * x)
    estados.append(h)
assert [round(v, 2) for v in estados] == [0.76, 0.36, 0.18]

# dh_t/dh_{t-1} = (1 - h_t^2) * wh
factores = [(1 - v * v) * wh for v in estados[1:]]
assert [round(f, 2) for f in factores] == [0.43, 0.48]
assert round(factores[0] * factores[1], 2) == 0.21
assert 0.5 ** 20 < 1e-6
print("OK: RNN")
