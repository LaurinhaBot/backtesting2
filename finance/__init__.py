# Módulo Financeiro

## Finalidade

Este módulo contém todas as funções relacionadas a cálculos financeiros, incluindo:

1. **P&L (Profit and Loss)**: Cálculo de ganhos e perdas brutos e líquidos
2. **Tributação**: Apuração de impostos sobre ganhos de derivativos
3. **Taxas**: Cálculo de comissões, spreads e slippage
4. **Performance**: Métricas financeiras detalhadas

## Responsabilidades

- `pnl_calculator.py`: Cálculo de P&L por operação, P&L acumulado, drawdown
- `tax_calculator.py`: Cálculo de impostos (PIS, COFINS, IR, etc.)

## Cálculos de P&L

### Operacional

```python
from finance import calculate_pnl, calculate_drawdown

# P&L por operação
pnl = calculate_pnl(
    entry_price=100000,
    exit_price=102000,
    volume=1,  # tamanho da posição
    commission=0.001,  # 0.1%
    slippage=0.0001  # 0.01%
)

# Drawdown máximo
drawdown = calculate_drawdown(equity_curve)
```

### Acumulado

- **Lucro Total**: Soma de todos os P&L
- **Retorno Anualizado**: Taxa de retorno ajustada ao ano
- **Volatilidade**: Desvio padrão dos retornos

## Cálculos de Tributação

### Derivativos no Brasil

| Imposto | Alíquota | Observações |
|---------|----------|-------------|
| PIS | 0.65% | Sobre lucro bruto |
| COFINS | 3.25% | Sobre lucro bruto |
| IR | 15-22.5%* | Sobre lucro líquido |
| IOF | 0.38% | Sobre transação |

*IR depende do período de detenção

### Exemplo

```python
from finance import calculate_taxes

taxes = calculate_taxes(
    profit=10000,  # lucro bruto
    holding_days=5,
    tax_rate=0.015  # alíquota IR
)

# Resultado
print(f"PIS: {taxes['pis']}")
print(f"COFINS: {taxes['cofins']}")
print(f"IR: {taxes['ir']}")
print(f"IOF: {taxes['iof']}")
print(f"Total Taxes: {taxes['total']}")
print(f"P&L Líquido: {taxes['net_profit']}")
```

## Depêndências

- `numpy`: Cálculos vetoriais eficientes
- `pandas`: Manipulação de dados financeiros
