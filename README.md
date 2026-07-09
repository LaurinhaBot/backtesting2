# Backtest Winner

Sistema de backtesting para derivativos (WIN - Mini Índice Bovespa).

## Estrutura

```
backtest-winner/
├── dados/
│   ├── metaTrader5_client.py  # Download via MT5 API
│   └── data_manager.py        # Salvamento em SQLite
│
├── backtest/
│   ├── backtest_engine.py     # Execução de backtest
│   ├── strategies.py          # Definição de estratégias
│   └── optimizer.py           # Otimização de parâmetros
│
├── finance/
│   ├── tax_calculator.py      # Cálculo de impostos
│   └── pnl_calculator.py      # Cálculo de P&L
│
├── strategies/
│   ├── strategy_base.py       # Interface abstrata
│   └── exemplos/              # Exemplos de estratégias
│
├── ui/
│   ├── main.py                # Interface de entrada
│   └── app.html               # Dashboard JavaScript
│
├── plot/
│   └── plotter.py             # Visualização de resultados
│
├── config/
│   └── settings.py            # Configurações (use .env)
│
├── tests/
├── requirements.txt
├── README.md
└── .env.example
```

## Instalação

```bash
cd backtest-winner
cp .env.example .env
# Edite .env com suas credenciais
pip install -r requirements.txt
```

## Uso Básico

```python
from dados.data_manager import DataStorage
from backtest.backtest_engine import run_backtest
from backtest.strategies import WIN_StrategyMA

# Carregar dados
storage = DataStorage('dados/winner.db')
data = storage.load_data('WIN', '2020-01-01', '2025-01-01')

# Executar backtest
stats = run_backtest(
    symbol='WIN',
    start_date='2020-01-01',
    end_date='2025-01-01',
    strategy_class=WIN_StrategyMA,
    commission=0.001
)

# Verificar métricas
print(f"Total Profit: {stats['total_profit']}")
print(f"Sharpe Ratio: {stats['sharpe_ratio']}")
print(f"Max Drawdown: {stats['max_drawdown']}")
```

## next

- [ ] Implementar download de dados MT5
- [ ] Criar DataStorage (SQLite)
- [ ] Implementar exemplos de estratégias
- [ ] Implementar otimização de parâmetros
- [ ] Criar interface de entrada de dados
- [ ] Implementar dashboard visual
