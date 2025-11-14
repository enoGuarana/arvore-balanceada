import math

def idGenerator(n, limite=128):
    if n < 0:
        raise ValueError("n deve ser um inteiro não negativo.")

    m = math.floor(math.log2(n + 1))
    i = n - (2**m - 1)
    return int(limite * (2 * i + 1) / (2 ** (m + 1)))
