"""Ejemplos numericos de la seccion 5: PE, FFN, residual, normalizacion, atencion y parametros."""
import math


def pe(t, d=4):
    out = []
    for i in range(d // 2):
        a = t / 10000 ** (2 * i / d)
        out += [math.sin(a), math.cos(a)]
    return out


def r(v):
    return [round(x, 2) for x in v]


assert r(pe(0)) == [0, 1, 0, 1]
assert r(pe(1)) == [0.84, 0.54, 0.01, 1.0]
assert r(pe(2)) == [0.91, -0.42, 0.02, 1.0]
e_de = [0.2, 0.1, 0.4, 0.3]
assert r([a + b for a, b in zip(e_de, pe(3))]) == [0.34, -0.89, 0.43, 1.3]
assert r([a + b for a, b in zip(e_de, pe(6))]) == [-0.08, 1.06, 0.46, 1.3]

# FFN con vectores fila: x W1, ReLU, W2
def por(x, W):
    return [sum(x[i] * W[i][j] for i in range(len(x))) for j in range(len(W[0]))]


h = por([1, 0.5], [[1, -1, 0], [0, 1, 1]])
assert h == [1, -0.5, 0.5]
assert por([max(0, v) for v in h], [[1, 0], [0, 1], [1, 1]]) == [1.5, 0.5]

# residual y normalizacion de capa
assert r([0.5 + 0.2, 0.5 - 0.1]) == [0.7, 0.4]
assert 0.1 ** 6 < 1.1e-6
x = [2, 4, 6, 8]
m = sum(x) / 4
s = math.sqrt(sum((v - m) ** 2 for v in x) / 4)
assert m == 5 and r([s]) == [2.24] and r([(v - m) / s for v in x]) == [-1.34, -0.45, 0.45, 1.34]

# pesos de atencion del ejemplo de Mancha
e = [math.exp(0.405), math.exp(0)]
assert r([v / sum(e) for v in e]) == [0.6, 0.4]


# parametros: unas 12 d^2 por bloque mas la entrada y la salida
def aprox(N, d, V):
    return N * 12 * d * d + 2 * V * d


assert round(aprox(2, 128, 65) / 1000) == 410
assert round(aprox(80, 8192, 32000) / 1e9) == 65
assert round(aprox(96, 12288, 50257) / 1e9) == 175
print("OK: arquitectura")
