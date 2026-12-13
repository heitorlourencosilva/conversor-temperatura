"""Lógica pura de conversão Celsius <-> Fahrenheit."""
import math

ZERO_ABSOLUTO_C = -273.15
ZERO_ABSOLUTO_F = -459.67
_TOL = 1e-9


class ErroConversao(ValueError):
    """Entrada inválida para conversão."""


def converter(valor, unidade):
    """Converte `valor` da `unidade` dada; devolve (resultado, unidade_destino)."""
    u = str(unidade).upper()
    if u not in ("C", "F"):
        raise ErroConversao(f"unidade desconhecida: '{unidade}' (use C ou F)")
    if not math.isfinite(valor):
        raise ErroConversao(f"valor inválido: {valor}")
    minimo = ZERO_ABSOLUTO_C if u == "C" else ZERO_ABSOLUTO_F
    if valor < minimo - _TOL:
        raise ErroConversao(
            f"valor abaixo do zero absoluto ({minimo} °{u}): {valor}")
    if u == "C":
        return valor * 9 / 5 + 32, "F"
    return (valor - 32) * 5 / 9, "C"
