"""Ejemplo numerico de atencion del cap 4 (3 tokens de la frase ancla: lugar, vivia, hidalgo; d_k = d_v = 2)."""
import math

# Paso 0: q = W_Q x, k = W_K x, v = W_V x
X = [[1, 0, 1], [1, 1, 1], [0, 0, 1]]
W_Q = [[1, 0, 0], [-1, 1, 1]]
W_K = [[1, -1, 0], [-1, 0, 1]]
W_V = [[1, -0.5, 0], [-1, 0.5, 1]]


def proyectar(W):
    return [[sum(w * x for w, x in zip(fila, xi)) for fila in W] for xi in X]


Q, K, V = proyectar(W_Q), proyectar(W_K), proyectar(W_V)
assert Q == [[1, 0], [1, 1], [0, 1]]
assert K == [[1, 0], [0, 0], [0, 1]]
assert V == [[1, 0], [0.5, 0.5], [0, 1]]
tokens = ["lugar", "vivia", "hidalgo"]
dk = 2


def softmax(fila):
    m = max(fila)
    e = [math.exp(x - m) for x in fila]
    s = sum(e)
    return [x / s for x in e]


def matmul(A, B):
    return [[sum(a * b for a, b in zip(fila, col)) for col in zip(*B)] for fila in A]


def mostrar(nombre, M):
    print(nombre)
    for t, fila in zip(tokens, M):
        print(f"  {t:6s}", "  ".join(f"{x:5.2f}" for x in fila))


def atencion(mascara=False):
    S = [[sum(q * k for q, k in zip(Qi, Kj)) / math.sqrt(dk) for Kj in K] for Qi in Q]
    if mascara:
        S = [[s if j <= i else -math.inf for j, s in enumerate(f)] for i, f in enumerate(S)]
    A = [softmax(f) for f in S]
    return S, A, matmul(A, V)


S, A, Z = atencion()
mostrar("S = QK^T / sqrt(d_k)", S)
mostrar("A = softmax(S)", A)
mostrar("Z = A V", Z)

esperado_A = [[0.50, 0.25, 0.25], [0.40, 0.20, 0.40], [0.25, 0.25, 0.50]]
esperado_Z = [[0.63, 0.37], [0.50, 0.50], [0.37, 0.63]]
for f, g in zip(A, esperado_A):
    assert all(abs(x - y) < 0.005 for x, y in zip(f, g)), "A no coincide con el valor esperado"
for f, g in zip(Z, esperado_Z):
    assert all(abs(x - y) < 0.005 for x, y in zip(f, g)), "Z no coincide con el valor esperado"

print()
Sm, Am, Zm = atencion(mascara=True)
mostrar("A con mascara causal", Am)
mostrar("Z con mascara causal", Zm)
assert all(Am[i][j] == 0 for i in range(3) for j in range(3) if j > i)
print("\nOK: atencion")

# cap 4: mascara causal y salida de la multi-cabeza
assert [[round(a, 2) for a in f] for f in Am] == [[1, 0, 0], [0.67, 0.33, 0], [0.25, 0.25, 0.5]]
assert [round(z, 2) for z in Zm[1]] == [0.83, 0.17]
assert [round(v, 2) for v in matmul([[0.6, 0.2]], [[1, 0.5], [-1, 2]])[0]] == [0.4, 0.7]
assert 4 * 3 * 32 * 128 == 3 * 128 * 128
print("OK: mascara y multi-cabeza")
