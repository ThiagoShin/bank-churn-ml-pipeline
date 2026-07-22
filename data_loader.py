#imports 
import pandas as pd
import numpy as np
import sqlite3
from sklearn.model_selection import train_test_split

# Configuração para reproducibilidade
RANDOM_STATE = 42

# Tratamento dos dados Categóricos
def load_data(excel_file: str, schema_file: str, query_file: str):

    # Carregando os dados
    df_f = pd.read_excel('BankCustomerChurnPrediction.xlsx')

    # Criar conexão com SQLite em memória
    conn = sqlite3.connect(':memory:')
    cursor = conn.cursor()

    # Executa o arquivo schema.sql
    with open(schema_file, 'r') as f:
        schema = f.read()
    cursor.executescript(schema)

    # Popula a tabela
    df_f.to_sql('customers', conn, if_exists='replace', index=False)

    # Lê e executa o arquivo query.sql
    with open(query_file, 'r') as g:
        query = g.read()

    df = pd.read_sql_query(query,conn)
    conn.close()
    return df

#if __name__ == '__main__':
#    df = load_data(
#        excel_file='BankCustomerChurnPrediction.xlsx',
#        schema_file='schema.sql',
#        query_file='query.sql'
#    )
    
#    print(f"Shape: {df.shape}")
 #   print(df.head())