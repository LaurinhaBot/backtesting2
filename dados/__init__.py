# Módulo de Dados

## Finalidade

Este módulo é responsável por todo o gerenciamento de dados para o sistema de backtesting:

1. **Conexão com MetaTrader 5**: Baixa dados históricos de candlesticks (OHLCV) via API do MT5 para o símbolo WIN (Mini Índice Bovespa).

2. **Armazenamento em SQLite**: Persiste os dados baixados em uma base de dados local para consultas rápidas durante o backtesting.

3. **Processamento**: Converte dados brutos do MT5 em formato adequado para o motor de backtesting (backtesting.py).

## Responsabilidades

- `metaTrader5_client.py`: Funções para conectar ao MT5, baixar dados históricos, validar períodos
- `data_manager.py`: Classes para CRUD em SQLite, schema do banco de dados, consultas otimizadas

## Dados Armazenados

| Campo | Tipo | Descrição |
|-------|------|-----------|
| timestamp | datetime | Hora da vela |
| open | float | Preço de abertura |
| high | float | Preço máximo da vela |
| low | float | Preço mínimo da vela |
| close | float | Preço de fechamento |
| volume | int | Volume negociado |

## Exemplo de Uso

```python
from dados import DataStorage, download_from_mt5

# Baixar dados
data = download_from_mt5(
    symbol='WIN',
    start_date='2024-01-01',
    end_date='2024-12-31'
)

# Salvar em SQLite
storage = DataStorage('dados/winner.db')
storage.save_symbols('WIN', data)

# Carregar dados
loaded_data = storage.load_symbols('WIN', '2024-01-01', '2024-12-31')
```

## Depêndências

- `MetaTrader5`: API oficial do MetaTrader 5
- `sqlite3`: Banco de dados (padrão do Python)
- `pandas`: Processamento de dados
