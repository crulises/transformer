"""Ejemplos numericos de softmax (cap 4), codificacion posicional (cap 5) capa de salida (cap 6) y SOM (cap 2)."""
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
# cap 2: una iteracion de SOM
x = (1, 0)
pesos = [(0.9, 0.2), (0.5, 0.5), (0.2, 0.8)]
assert cerca([math.dist(x, w) for w in pesos], [0.22, 0.71, 1.13])
nuevos = [[wi + 0.5 * h * (xi - wi) for wi, xi in zip(w, x)] for w, h in zip(pesos, (1, 0.5, 0.0625))]
for n, esperado in zip(nuevos, [(0.95, 0.10), (0.625, 0.375), (0.225, 0.775)]):
    assert all(abs(a - b) < 1e-9 for a, b in zip(n, esperado))
# cap 2: actualizacion de un embedding
assert cerca([e - 0.5 * g for e, g in zip((0.5, 0.5), (0.2, -0.4))], [0.4, 0.7])

# cap 5: representacion contextualizada de "Mancha"
mezcla = lambda v: [0.6 * 0.5 + 0.4 * x for x in v]
assert cerca(mezcla((1, 0)), [0.7, 0.3]) and cerca(mezcla((0, 1)), [0.3, 0.7])
print("OK: softmax, posicion, salida, SOM, embedding y contexto")
