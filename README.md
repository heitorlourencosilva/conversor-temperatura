# conversor-temperatura

Converte temperaturas entre Celsius e Fahrenheit.

## Uso
    python3 -m conversor <valor> <C|F>
    temp <valor> <C|F>        # após `pip install -e .`

Exemplos:

    $ temp 100 C
    212.0 °F
    $ temp 212 f
    100.0 °C

Unidade aceita maiúscula/minúscula. Resultado com 1 casa decimal. Valores abaixo do zero absoluto (-273.15 °C / -459.67 °F), valores não numéricos, unidades desconhecidas e número errado de argumentos geram erro no stderr e código ≠ 0.

## Testes
    python3 -m pytest
