import sqlite3
import os

def carregar_para_sql(df, nome_tabela="cotacoes_mercado"):
    if df is None or df.empty:
        print("Erro: DataFrame vazio. Nada para carregar.")
        return
    
    try:
        # Garante que a pasta data existe
        if not os.path.exists('data'):
            os.makedirs('data')

        # 1. Conectar ao Banco de Dados (Cria o arquivo se não existir)
        conn = sqlite3.connect('data/market_data.db')
        
        # 2. Salvar os dados usando o método do próprio Pandas
        # O pandas usa o sqlite3 por baixo dos panos de forma nativa
        df.to_sql(nome_tabela, conn, if_exists='append', index=False)
        
        # 3. Fechar a conexão
        conn.close()
        
        print(f"✅ Sucesso! {len(df)} registros salvos no banco SQLite.")
        
    except Exception as e:
        print(f"❌ Erro ao salvar no banco: {e}")