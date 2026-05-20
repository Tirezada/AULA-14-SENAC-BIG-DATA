import pandas as pd
import numpy as np 

df_moveis = pd.read_csv('planilha_moveis.csv')

df_moveis['Receita Total'] = df_moveis['Vendidos'] * df_moveis['Preco'] #CRIANDO TABELA DE REPRESENTATIVIDADE FINANCEIRA (QNT DE PRODUTOS VENDIDSO * PREÇO UNITÁRIO DO PRODUTO)
array_rep_fin = np.array(df_moveis['Receita Total'])

q1_vendas = np.quantile(array_rep_fin, 0.25)
q2_vendas = np.quantile(array_rep_fin, 0.50)
q3_vendas = np.quantile(array_rep_fin, 0.75)

print(f'A faixa dos menores valores de venda, é: {q1_vendas:.2f}')
print(f'A faixa central de vendas, é: {q2_vendas:.2f}')
print(f'A faixa dos produtos com maior representatividade financeira, é: {q3_vendas:.2f}')


