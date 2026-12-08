# python -m venv venv 
# source ./venv/scripts/activate
# pip install -r requirements.txt
# pip install pandas
# ou 
# pip install openpyxl

import pandas as pd 
# Recebendo os dados 

df_vendas = pd.read_excel('./aula02/vendas_eletronicos.xlsx')
print(df_vendas.head(10))
print(df_vendas[['Produto', 'Faturamento Total (R$)']].head(10))

print('\n\nTotal do Faturamento')
print(f'Total: R$ {df_vendas["Faturamento Total (R$)"].sum()}')

print('\n\nMaior Valor Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].max()}')

print('\n\nMenor Valor Faturamento')
print(f'Valor: R$ {df_vendas["Faturamento Total (R$)"].min()}')

print('\n\nMédia do Faturamento')
print(f'Valor: R$ {round(df_vendas["Faturamento Total (R$)"].mean(), 2)}')


print('\n\nProdutos com nivel de satisfação alta')
print(df_vendas[df_vendas["Satisfacao"] == "ALTO"])