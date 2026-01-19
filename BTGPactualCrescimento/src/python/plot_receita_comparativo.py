import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd
from src.python.data_loader import carregar_dados_historicos, carregar_projecao

def plot():
    df_hist = carregar_dados_historicos()
    df_media = carregar_projecao('receita_media')
    df_otimista = carregar_projecao('receita_otimista')
    df_pessimista = carregar_projecao('receita_pessimista')
    
    plt.figure(figsize=(12, 7))
    
    # Historico
    plt.plot(df_hist['ano'], df_hist['receita_bi'], 'bo-', linewidth=2, label='Histórico')
    
    # Projecoes
    plt.plot(df_media['Ano'], df_media['Valor'], 'b--', label='Projeção Média')
    
    # Cone de incerteza (pessimista a otimista)
    plt.fill_between(df_media['Ano'], df_pessimista['Valor'], df_otimista['Valor'], color='blue', alpha=0.1, label='Intervalo de Confiança')
    
    plt.title('Análise Completa de Crescimento de Receita (2020-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Receita (R$ Bilhões)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    plt.savefig('output/05_receita_comparativa_cone.png')
    plt.close()
    print("Gerado: output/05_receita_comparativa_cone.png")

if __name__ == "__main__":
    plot()
