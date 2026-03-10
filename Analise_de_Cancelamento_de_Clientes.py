# Importação de bibliotecas e dados
import pandas as pd
import plotly.express as px # Cria gráficos

tabela = pd.read_csv('cancelamentos.csv')
print(tabela)

# Limpeza dos dados (Data Cleaning)

tabela = tabela.drop('CustomerID', axis=1) # Remoção de colunas não úteis
tabela = tabela.dropna() # Remoção de valores vazios

# Verificação de quantos clientes cancelaram
print(tabela['cancelou'].value_counts())
print(tabela['cancelou'].value_counts(normalize=True))

# Investigação de problemas
print(tabela.groupby('duracao_contrato').mean(numeric_only=True))

# Criação de histogramas - Em resumo uma representação gráfica composta por barras contínuas.
# Onde no qual, mostra a distribuição de frequências de conjuntos numéricos.
for coluna in tabela.columns:
    grafico = px.histogram(tabela, x=coluna, color='cancelou')
    grafico.show()

# Ajuste de dados
tabela = tabela[tabela['ligacoes_callcenter']<=5]
tabela = tabela[tabela['dias_atraso']<=20]

print('Análise concluída!')


