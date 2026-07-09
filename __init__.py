# Sistema de Backtesting para Derivativos WIN (Mini Índice Bovespa)

## Visão Geral

Este sistema foi desenvolvido para realizar backtesting de estratégias de trading em derivativos, especificamente focado no Mini Índice Bovespa (WIN).

## Arquitetura

O projeto segue uma arquitetura modular com separação clara de responsabilidades:

- **dados/**: Gerenciamento de dados e conexão com MetaTrader 5
- **backtest/**: Motor de backtesting baseado em backtesting.py
- **finance/**: Cálculos financeiros, P&L e tributação
- **strategies/**: Estratégias de trading
- **config/**: Configurações e credenciais
- **ui/**: Interface de usuário
- **plot/**: Visualização de resultados

## Requisitos

```
MetaTrader5>=5.0.40.2
pandas>=2.0
numpy>=1.26
matplotlib>=3.8
sqlite3
python-dotenv>=1.0
plotly>=5.18
backtesting>=2.4
```

## Uso

```bash
# Ativar ambiente virtual
source venv/bin/activate

# Executar backtest
python -m backtest.run_backtest \
    --symbol WIN \
    --start-date 2024-01-01 \
    --end-date 2024-12-31 \
    --strategy WIN_StrategyMA

# Otimizar parâmetros
python -m backtest.run_optimization \
    --symbol WIN \
    --start-date 2024-01-01 \
    --end-date 2024-12-31 \
    --strategy WIN_StrategyMA
```

## Próximos Passos

1. Implementar conexão com MetaTrader 5
2. Criar salvamento em SQLite
3. Desenvolver estratégias
4. Implementar interface de usuário
5. Testar com dados reais
