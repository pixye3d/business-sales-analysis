from pathlib import Path
import pandas as pd

# Caminhos: o script pode ser executado a partir da pasta do projeto.
ROOT = Path(__file__).resolve().parents[1]
ARQUIVO_ENTRADA = ROOT / "data" / "vendas.csv"
PASTA_RELATORIOS = ROOT / "reports"
PASTA_RELATORIOS.mkdir(exist_ok=True)

# 1. Carregar os dados
df = pd.read_csv(ARQUIVO_ENTRADA, parse_dates=["data_pedido"])

# 2. Validar e preparar os dados
colunas_obrigatorias = [
    "data_pedido", "pedido_id", "cliente", "regiao", "produto",
    "quantidade", "preco_unitario", "desconto_pct", "vendedor", "canal"
]
faltantes = [col for col in colunas_obrigatorias if col not in df.columns]
if faltantes:
    raise ValueError(f"Colunas ausentes no arquivo: {faltantes}")

df = df.drop_duplicates(subset=["pedido_id"]).copy()
df = df.dropna(subset=["data_pedido", "produto", "quantidade", "preco_unitario"])
df["receita_bruta"] = df["quantidade"] * df["preco_unitario"]
df["valor_desconto"] = df["receita_bruta"] * df["desconto_pct"]
df["receita_liquida"] = df["receita_bruta"] - df["valor_desconto"]
df["mes"] = df["data_pedido"].dt.to_period("M").astype(str)

# 3. Indicadores gerais
faturamento = df["receita_liquida"].sum()
pedidos = df["pedido_id"].nunique()
clientes = df["cliente"].nunique()
ticket_medio = faturamento / pedidos if pedidos else 0

print("\n=== RESUMO COMERCIAL ===")
print(f"Faturamento líquido: R$ {faturamento:,.2f}")
print(f"Pedidos: {pedidos}")
print(f"Clientes únicos: {clientes}")
print(f"Ticket médio por pedido: R$ {ticket_medio:,.2f}")

# 4. Análises por dimensão
por_mes = df.groupby("mes", as_index=False)["receita_liquida"].sum()
por_produto = (df.groupby("produto", as_index=False)["receita_liquida"]
                 .sum().sort_values("receita_liquida", ascending=False))
por_vendedor = (df.groupby("vendedor", as_index=False)["receita_liquida"]
                  .sum().sort_values("receita_liquida", ascending=False))
por_regiao = (df.groupby("regiao", as_index=False)["receita_liquida"]
                .sum().sort_values("receita_liquida", ascending=False))

# 5. Exportar relatórios
por_mes.to_csv(PASTA_RELATORIOS / "faturamento_mensal.csv", index=False, encoding="utf-8-sig")
por_produto.to_csv(PASTA_RELATORIOS / "vendas_por_produto.csv", index=False, encoding="utf-8-sig")
por_vendedor.to_csv(PASTA_RELATORIOS / "vendas_por_vendedor.csv", index=False, encoding="utf-8-sig")
por_regiao.to_csv(PASTA_RELATORIOS / "vendas_por_regiao.csv", index=False, encoding="utf-8-sig")

print("\nRelatórios exportados para a pasta reports/.")
