import matplotlib.pyplot as plt
from src.python.data_loader import carregar_dados_historicos, carregar_projecao

def plot():
    df_hist = carregar_dados_historicos()
    df_proj = carregar_projecao('receita_media')
    
    fig, axs = plt.subplots(2, 2, figsize=(12, 10))
    
    # Receita Hist
    axs[0, 0].bar(df_hist['ano'], df_hist['receita_bi'], color='blue')
    axs[0, 0].set_title('Receita Histórica')
    
    # Lucro Hist
    axs[0, 1].plot(df_hist['ano'], df_hist['lucro_liq_bi'], 'r-o')
    axs[0, 1].set_title('Lucro Histórico')
    
    # Projecao Receita
    axs[1, 0].plot(df_proj['Ano'], df_proj['Valor'], 'g--')
    axs[1, 0].set_title('Projeção Receita')
    
    # Scatter AUM vs ROE
    axs[1, 1].scatter(df_hist['aum_tri'], df_hist['roe_pct'])
    axs[1, 1].set_title('AUM vs ROE')
    
    plt.tight_layout()
    plt.savefig('output/30_resumo_dashboard.png')
    plt.close()
    print("Gerado: output/30_resumo_dashboard.png")

if __name__ == "__main__":
    plot()
