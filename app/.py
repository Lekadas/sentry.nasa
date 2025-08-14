import requests
import pandas as pd
import matplotlib.pyplot as plt
import openpyxl 

# URL da API Sentry
url = "https://ssd-api.jpl.nasa.gov/sentry.api"

# Realiza a requisição GET
response = requests.get(url)

# Verifica se a requisição foi bem-sucedida
if response.status_code == 200:
    # Converte a resposta para JSON
    data = response.json()
    # Exibe os dados
    print(data)
else:
    print(f"Erro ao acessar a API: {response.status_code}")

# Converte o resultado da API para um DataFrame do pandas
df = pd.json_normalize(data['data'])
print(df.columns)  # Adicione esta linha para inspecionar as colunas

# Salva o DataFrame em um arquivo CSV
output_csv = 'sentry_data.csv'
df.to_csv(output_csv, index=False)

# Ler o arquivo CSV para verificar os dados e depois salvar em Excel
df = pd.read_csv(output_csv)
output_file = 'sentry2_data.xlsx'
df.to_excel(output_file, index=False)

# Contar o número de columnas e linhas no arquivo Excel
print(f"Número de linhas: {len(df)}")
print(f"Número de colunas: {len(df.columns)}") 

# Criar um gráfico de barras para visualizar os 10 maiores asteroides por diâmetro com precisão no tamanho exibido no eixo Y
df['diameter'] = df['diameter'].replace({'<1': 0.5, '>1000': 1000})
df['diameter'] = pd.to_numeric(df['diameter'], errors='coerce')
top_10 = df.nlargest(10, 'diameter')
plt.figure(figsize=(10, 6))
plt.bar(top_10['fullname'], top_10['diameter'], color='red')
plt.xlabel('Nome Completo do Asteroide')
plt.ylabel('Diâmetro (km)')
plt.title('Top 10 Maiores Asteroides por Diâmetro')
plt.xticks(rotation=45, ha='right')
plt.tight_layout()
plt.show()
