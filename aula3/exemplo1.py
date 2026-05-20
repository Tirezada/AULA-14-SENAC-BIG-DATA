import pandas as pd
import numpy as np 

df_custos = pd.read_csv('planilha_de_custos.csv')
print('\nDados Obtidos:')
print(100 * '-')
#print(df_custos.to_string(index=False))

#CRIANDO UMA NOVA TABELA
df_custos['Custo Total (R$)'] = (
    df_custos['Preco de Compra (R$)'] 
    + (df_custos['Preco de Compra (R$)'] * (df_custos['Imposto (%)'] / 100 )) 
    + df_custos['Frete (R$)'] 
    + df_custos['Taxa Operacional (R$)']
)


#print(df_custos[['Produto', 'Custo Total (R$)']])
#print(df_custos)

#-------------------------------------------------------------------------
#NUMPY
array_custo_total = np.array(df_custos['Custo Total (R$)'])
print(array_custo_total)

print('\nMedidas de Tendência Central:')
print(30 * '=')

media = np.mean(array_custo_total)
print(f'\nMédia dos Custos: {media:.2f}')

mediana = np.median(array_custo_total)
print(f'Mediana dos Custos: {mediana:.2f}')

#-------------------------------------------------------------------------
#QUARTIS
q1 = np.quantile(array_custo_total, 0.25) #25%
q2 = np.quantile(array_custo_total, 0.50) #50%
q3 = np.quantile(array_custo_total, 0.75) #75%

print('\nMedidas de Posição:')
print(30 * '=')
print(f'\nQ1: {q1:.2f} \nQ2: {q2:.2f} \nQ3: {q3:.2f}')