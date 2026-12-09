import pandas as pd
import numpy as np

df_planilha_de_custo = pd.read_csv('./aula02/planilha_de_custos.csv')

print(df_planilha_de_custo.head())

# Preparando os dados
df_planilha_de_custo['Custo Total (R$)'] = (
    df_planilha_de_custo['Preco de Compra (R$)'] +
    (df_planilha_de_custo['Preco de Compra (R$)'] *
     df_planilha_de_custo['Imposto (%)'] / 100) +
    df_planilha_de_custo['Frete (R$)'] +
    df_planilha_de_custo['Taxa Operacional (R$)']
)

print('\n\nExibindo os Custos dos Produtos')

print(df_planilha_de_custo[['Produto', 'Custo Total (R$)']])


# Numpy
# Biblioteca para trabalhar com cálculos em Python
# Array Numpy - Ganho de performance

array_custo_total = np.array(df_planilha_de_custo['Custo Total (R$)'])

media = np.mean(array_custo_total)

print(f'\n\nMédia: {media}')