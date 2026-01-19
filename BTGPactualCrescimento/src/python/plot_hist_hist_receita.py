import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(8, 6))
    plt.hist(df['receita_bi'], bins=5, color='green', edgecolor='black', alpha=0.7)
    
    plt.title('Histograma da Receita (2020-2024)')
    plt.xlabel('Receita (Bi)')
    plt.ylabel('Frequência')
    
    plt.savefig('output/18_hist_receita.png')
    plt.close()
    print("Gerado: output/18_hist_receita.png")

if __name__ == "__main__":
    plot()
