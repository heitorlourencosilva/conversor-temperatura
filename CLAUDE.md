# conversor-temperatura

CLI `temp` (Python 3 + pytest, sem outras dependências) que converte Celsius ↔ Fahrenheit.

## Estrutura
- `conversor/conversao.py`: lógica pura. `conversor/cli.py`: CLI. `tests/`: pytest.

## Comandos
- Testes: `python3 -m pytest`
- Executar: `python3 -m conversor 100 C` (ou `temp 100 C` após `pip install -e .`)

## Fluxo
- Uma branch por ticket (`HEI-<n>-<descricao>`); nunca commit direto na `main`.
- Testes primeiro (TDD). O QA faz o merge na `main` após aprovar.
- Push das branches para `origin`; sem Pull Requests.
