import pandas as pd

# Recebendo os dados
df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')

# Exibindo os primeiros registros
print('\nDADOS DAS VENDAS')
print(df_vendas.head(10))

print('\nTOTAL DE UNIDADES VENDIDAS')
print(f'Total: {df_vendas['Unidades Vendidas'].sum()}')

print('\nMÉDIA DOS PREÇOS')
print(f'Média: R$ {df_vendas["Preco por Unidade (R$)"].mean()}')

print('\nMAIOR FATURAMENTO')
print(f'Maior valor: R$ {df_vendas["Faturamento Total (R$)"].max()}')

print('\nMENOR FATURAMENTO')
print(f'Menor valor: R$ {df_vendas["Faturamento Total (R$)"].min()}')

print('\nBAIXA SATISFAÇÃO')
print(df_vendas[df_vendas["Satisfacao"] == "BAIXO"])

print('\nFATURAMENTO ACIMA DA MÉDIA')

media_faturamento = df_vendas['Faturamento Total (R$)'].mean()

print(df_vendas[df_vendas['Faturamento Total (R$)'] > media_faturamento])