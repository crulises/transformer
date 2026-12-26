"""Ejemplos numericos de softmax (cap 4), codificacion posicional (cap 5) y capa de salida (cap 6)."""
import math


def softmax(s):
    e = [math.exp(x) for x in s]
    return [x / sum(e) for x in e]


def cerca(a, b):
    return all(abs(x - y) < 0.005 for x, y in zip(a, b))


# cap 4: fila de vivia
s = [1 / math.sqrt(2), 0, 1 / math.sqrt(2)]
assert cerca([math.exp(x) for x in s], [2.03, 1.00, 2.03])
assert cerca(softmax(s), [0.40, 0.20, 0.40])

# cap 5: PE con d_model = 4
pe = lambda t: [math.sin(t), math.cos(t), math.sin(t / 100), math.cos(t / 100)]
assert cerca(pe(0), [0, 1, 0, 1])
assert cerca(pe(1), [0.84, 0.54, 0.01, 1.00])

# cap 6: capa lineal de salida y softmax
W = [[1, 0], [0, 1], [1, -2]]
h = [2, 1]
puntuaciones = [sum(w * x for w, x in zip(fila, h)) for fila in W]
assert puntuaciones == [2, 1, 0]
assert cerca(softmax(puntuaciones), [0.67, 0.24, 0.09])
print("OK: softmax, posicion y salida")
