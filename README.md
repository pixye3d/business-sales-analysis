# Business Sales Analysis

Projeto demonstrativo de análise comercial com Python e Pandas.

> **Aviso:** a base `data/vendas.csv` contém dados inteiramente fictícios, criados apenas para estudo e demonstração.

## Objetivo
Analisar vendas e gerar indicadores que apoiem decisões comerciais.

## Tecnologias
- Python
- Pandas
- CSV

## Como executar no Windows
1. Extraia o ZIP.
2. Abra a pasta `business-sales-analysis` no VS Code.
3. Abra o terminal integrado (`Terminal > New Terminal`).
4. Instale a dependência:
   ```bash
   py -m pip install pandas
   ```
5. Execute:
   ```bash
   py src/analise.py
   ```

## Perguntas de negócio
- Qual é o faturamento líquido?
- Qual é o ticket médio por pedido?
- Quais produtos geram mais receita?
- Como o faturamento evolui mês a mês?
- Quais vendedores e regiões têm maior receita?

## Estrutura
- `data/`: base fictícia de vendas.
- `src/`: código de análise.
- `reports/`: relatórios CSV gerados pelo script.

## Próximas melhorias
- Adicionar gráficos.
- Investigar sazonalidade.
- Comparar vendedores considerando metas.
- Criar uma versão em dashboard no Power BI.
- Documentar recomendações de negócio.
