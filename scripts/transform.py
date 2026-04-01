import pandas as pd
from datetime import datetime

def transformar_dados(dados_brutos):
    if not dados_brutos:
        return None
    
    lista_moedas = []
    for moeda, info in dados_brutos.items():
        lista_moedas.append({
            'moeda': info['code'],
            'nome': info['name'],
            'valor_compra': float(info['bid']),
            'valor_venda': float(info['ask']),
            'variacao': float(info['varBid']),
            'data_api': info['create_date']
        })
    
    df = pd.DataFrame(lista_moedas)
    df['processado_em'] = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
    df['status_mercado'] = df['variacao'].apply(lambda x: 'Baixa' if x < 0 else 'Alta')
    
    return df