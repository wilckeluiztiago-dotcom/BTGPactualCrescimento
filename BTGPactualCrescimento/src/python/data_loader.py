import pandas as pd
import numpy as np

def carregar_dados_historicos():
    """Carrega os dados historicos PROCESSADOS PELO FORTRAN."""
    arquivo = 'output/fortran_historico.csv'
    try:
        df = pd.read_csv(arquivo)
    except FileNotFoundError:
        # Fallback apenas se fortran nao rodou (mas idealmente deve rodar)
        print(f"AVISO: {arquivo} nao encontrado. Lendo original.")
        df = pd.read_csv('data/historico_btg.csv')
    return df

def carregar_projecao(tipo):
    """
    Carrega projecoes geradas pelo Fortran.
    tipo: 'receita_media', 'receita_otimista', 'receita_pessimista', 'lucro_linear'
    """
    mapa_arquivos = {
        'receita_media': 'output/projecao_receita_media.csv',
        'receita_otimista': 'output/projecao_receita_otimista.csv',
        'receita_pessimista': 'output/projecao_receita_pessimista.csv',
        'lucro_linear': 'output/projecao_lucro_linear.csv'
    }
    
    arquivo = mapa_arquivos.get(tipo)
    if not arquivo:
        raise ValueError(f"Tipo de projecao desconhecido: {tipo}")
        
    # O arquivo Fortran tem formato: index valor
    # Vamos ler assumindo separador de espaço
    df = pd.read_csv(arquivo, delim_whitespace=True, names=['Index', 'Valor'])
    
    # Ajustar o ano: 2024 + Index
    df['Ano'] = 2024 + df['Index']
    
    return df
