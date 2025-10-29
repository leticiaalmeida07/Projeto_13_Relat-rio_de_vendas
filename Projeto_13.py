import pandas as pd 
import random


lojas = ["Loja Centro", "Loja Norte", "Loja Sul", "Loja Leste", "Loja Oeste"]


#  1. Configurar lojas e dias
lojas = [f"Loja {i}" for i in range(1, 6)]
dias = [f"Dia {i}" for i in range(1, 8)]

# 2. Gerar valores de vendas (100 a 1000 reais) aleatoriamente
dados = {
    loja: [random.randint(100, 1000) for _ in dias]
    for loja in lojas
}

#  3. Criar DataFrame (linhas = dias, colunas = lojas)
df = pd.DataFrame(dados, index=dias)

#  4. Calcular o total de vendas por loja (coluna)
total_por_loja = df.sum()

#  5. Descobrir qual loja vendeu mais na semana
loja_top = total_por_loja.idxmax()
venda_top = total_por_loja.max()

#  6. Calcular o valor médio diário geral
media_diaria_geral = df.values.mean()

#  7. Mostrar resultados
print("📊 VENDAS DIÁRIAS (R$):\n")
print(df, "\n")

print("💰 TOTAL DE VENDAS POR LOJA:\n")
print(total_por_loja, "\n")

print(f"🏆 Loja com MAIOR venda semanal: {loja_top} (R$ {venda_top:,.2f})\n")
print(f"📈 Valor MÉDIO DIÁRIO GERAL: R$ {media_diaria_geral:,.2f}")
