import subprocess
import sys

from conversor.cli import main


def run(capsys, *args):
    code = main(list(args))
    out = capsys.readouterr()
    return code, out.out, out.err


def test_ca1(capsys):
    assert run(capsys, "100", "C") == (0, "212.0 °F\n", "")


def test_ca2(capsys):
    assert run(capsys, "212", "F") == (0, "100.0 °C\n", "")


def test_ca3(capsys):
    assert run(capsys, "-40", "C") == (0, "-40.0 °F\n", "")


def test_ca4_arredonda_1_casa(capsys):
    assert run(capsys, "36.6", "C") == (0, "97.9 °F\n", "")


def test_unidade_minuscula(capsys):
    assert run(capsys, "100", "c")[1] == "212.0 °F\n"


def test_ca5_valor_nao_numerico(capsys):
    code, out, err = run(capsys, "abc", "C")
    assert code != 0 and out == "" and "abc" in err


def test_ca6_unidade_desconhecida(capsys):
    code, out, err = run(capsys, "10", "K")
    assert code != 0 and out == "" and "K" in err


def test_ca7_limites(capsys):
    assert run(capsys, "-273.15", "C")[0] == 0
    assert run(capsys, "-459.67", "F")[0] == 0
    assert run(capsys, "-274", "C")[0] != 0
    assert run(capsys, "-460", "F")[0] != 0


def test_ca8_argumentos_errados(capsys):
    for args in [(), ("10",), ("10", "C", "extra")]:
        code, out, err = run(capsys, *args)
        assert code != 0 and out == "" and "uso" in err.lower()


def test_python_m_conversor():
    r = subprocess.run([sys.executable, "-m", "conversor", "100", "C"],
                       capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout == "212.0 °F\n"
