# Módulo de Backtesting

## Finalidade

Este módulo contém o motor principal de backtesting, implementado utilizando a biblioteca **backtesting.py**. Ele é responsável por:

1. **Executar Backtests**: Simular a execução de estratégias históricas com dados OHLCV
2. **Otimização de Parâmetros**: Encontrar os melhores parâmetros para cada estratégia usando grid search
3. **Gerenciar Estratégias**: Fornecer interface para implementar e rodar estratégias declarativas
4. **Calcular Métricas**: Gerar métricas de performance automaticamente (Sharpe, Sortino, Calmar, Drawdown, etc.)

## Estrutura

| Arquivo | Finalidade |
|---------|------------|
| `backtest_engine.py` | Funções para executar backtest e otimização |
| `strategies.py` | Exemplos de estratégias (MA crossover, RSI, MACD) |
| `optimizer.py` | Funções específicas para otimização de parâmetros |

## Como Funciona

### Backtest Básico

```python
from backtest import run_backtest, load_data

# Carregar dados
data = load_data('WIN', '2024-01-01', '2024-12-31')

# Executar backtest
stats = run_backtest(
    symbol='WIN',
    start_date='2024-01-01',
    end_date='2024-12-31',
    strategy_class=WIN_StrategyMA,
    commission=0.001
)

# Métricas
print(f"Total Profit: {stats['total_profit']}%")
print(f"Sharpe Ratio: {stats['sharpe_ratio']}")
print(f"Max Drawdown: {stats['max_drawdown']}%")
```

### Otimização de Parâmetros

```python
from backtest import run_optimization

# Otimizar parâmetros de MA crossover
result = run_optimization(
    symbol='WIN',
    start_date='2024-01-01',
    end_date='2024-12-31',
    strategy_class=WIN_StrategyMA,
    param_grid={
        'fast_period': [5, 10, 15, 20],
        'slow_period': [20, 30, 50, 100],
    }
)

# Melhores parâmetros
print(f"Best Params: {result['best_params']}")
print(f"Best Sharpe: {result['best_sharpe']}")
```

## Métricas Disponíveis

- `total_profit`: Lucro total ($)
- `total_profit_percent`: Lucro total (%)
- `sharpe_ratio`: Razão de Sharpe
- `sortino_ratio`: Razão de Sortino
- `calmar_ratio`: Razão de Calmar
- `max_drawdown`: Drawdown máximo ($)
- `max_drawdown_percent`: Drawdown máximo (%)
- `equity_curve`: Curva de equity
- `trades`: Lista de operações realizadas

## Depêndências

- `backtesting>=2.4`: Biblioteca principal de backtesting
- `pandas`: Manipulação de dados temporais
- `numpy`: Operações numéricas
