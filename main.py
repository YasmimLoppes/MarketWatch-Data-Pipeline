from scripts.extract import buscar_dados
from scripts.transform import transformar_dados
from scripts.load import carregar_para_sql

def executar_pipeline():
    print("🚀 Iniciando Pipeline: MarketWatch-Data-Pipeline...")
    
    # 1. ETAPA: EXTRAÇÃO (API)
    print("📥 Coletando dados da AwesomeAPI...")
    dados_brutos = buscar_dados()
    
    if dados_brutos:
        # 2. ETAPA: TRANSFORMAÇÃO (Pandas)
        print("⚙️ Tratando dados com Pandas e aplicando regras de negócio...")
        df_limpo = transformar_dados(dados_brutos)
        
        if df_limpo is not None:
            # Mostra o que estamos prestes a salvar
            print(df_limpo[['moeda', 'valor_compra', 'status_mercado']])
            
            # 3. ETAPA: CARGA (SQL)
            print("💾 Persistindo dados no Banco de Dados SQL (SQLite)...")
            carregar_para_sql(df_limpo)
            
            print("\n✨ Pipeline executado com sucesso total!")
        else:
            print("⚠️ Falha na transformação dos dados.")
    else:
        print("❌ Falha na extração. Verifique a conexão com a API.")

if __name__ == "__main__":
    executar_pipeline()