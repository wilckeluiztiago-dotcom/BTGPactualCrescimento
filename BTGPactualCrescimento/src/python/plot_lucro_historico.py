import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    ax = sns.barplot(x='ano', y='lucro_liq_bi', data=df, palette='magma')
    
    for i in ax.containers:
        ax.bar_label(i, fmt='%.1f')
        
    plt.title('Histórico de Lucro Líquido (2020-2024)')
    plt.xlabel('Ano')
    plt.ylabel('Lucro Líquido (R$ Bilhões)')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    
    plt.savefig('output/06_lucro_historico.png')
    plt.close()
    print("Gerado: output/06_lucro_historico.png")

if __name__ == "__main__":
    plot()
