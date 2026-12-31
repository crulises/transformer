"""Ejemplo de BPE de la subseccion De texto a tokens (cap 2)."""
from collections import Counter


def pares(corpus):
    c = Counter()
    for simbolos, n in corpus:
        for par in zip(simbolos, simbolos[1:]):
            c[par] += n
    return c


def unir(simbolos, par):
    out, i = [], 0
    while i < len(simbolos):
        if tuple(simbolos[i:i + 2]) == par:
            out.append(par[0] + par[1])
            i += 2
        else:
            out.append(simbolos[i])
            i += 1
    return out


corpus = [(list("lugar"), 3), (list("hogar"), 2), (list("mar"), 2)]
reglas = []
for esperado, veces in ((("a", "r"), 7), (("g", "ar"), 5)):
    conteo = pares(corpus)
    (par, n), = conteo.most_common(1)
    assert (par, n) == (esperado, veces), (par, n)
    assert list(conteo.values()).count(n) == 1, "empate"
    reglas.append(par)
    corpus = [(unir(s, par), k) for s, k in corpus]

assert [s for s, _ in corpus] == [["l", "u", "gar"], ["h", "o", "gar"], ["m", "ar"]]
nueva = list("rogar")
for par in reglas:
    nueva = unir(nueva, par)
assert nueva == ["r", "o", "gar"]
print("OK: BPE")
