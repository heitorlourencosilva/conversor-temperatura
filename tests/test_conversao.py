import pytest

from conversor.conversao import ErroConversao, converter


def test_ca1_celsius_para_fahrenheit():
    assert converter(100, "C") == (212.0, "F")


def test_ca2_fahrenheit_para_celsius():
    assert converter(212, "F") == (100.0, "C")


def test_ca3_menos_40():
    assert converter(-40, "C")[0] == -40.0


def test_unidade_minuscula():
    assert converter(100, "c") == (212.0, "F")
    assert converter(212, "f") == (100.0, "C")


def test_ca5_ca6_unidade_desconhecida():
    with pytest.raises(ErroConversao):
        converter(10, "K")


def test_ca7_limites_validos():
    assert converter(-273.15, "C")[0] == pytest.approx(-459.67)
    assert converter(-459.67, "F")[0] == pytest.approx(-273.15)


@pytest.mark.parametrize("v,u", [(-274, "C"), (-460, "F")])
def test_ca7_abaixo_do_zero_absoluto(v, u):
    with pytest.raises(ErroConversao):
        converter(v, u)


@pytest.mark.parametrize("v", [float("nan"), float("inf")])
def test_nao_finito(v):
    with pytest.raises(ErroConversao):
        converter(v, "C")
