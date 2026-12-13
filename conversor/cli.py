"""Interface de linha de comando: temp <valor> <C|F>."""
import sys

from .conversao import ErroConversao, converter

USO = "Uso: temp <valor> <C|F>   (ex.: temp 100 C)"


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 2:
        print(USO, file=sys.stderr)
        return 2
    texto, unidade = argv
    try:
        valor = float(texto)
    except ValueError:
        print(f"Erro: valor não numérico: '{texto}'\n{USO}", file=sys.stderr)
        return 1
    try:
        resultado, destino = converter(valor, unidade)
    except ErroConversao as e:
        print(f"Erro: {e}", file=sys.stderr)
        return 1
    texto_res = f"{resultado:.1f}"
    if texto_res == "-0.0":
        texto_res = "0.0"
    print(f"{texto_res} °{destino}")
    return 0
