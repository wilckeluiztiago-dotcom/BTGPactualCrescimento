import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='ano', y='aum_tri', data=df, palette='Blues_d')
    
    plt.title('Histórico de Assets Under Management (AUM)')
    plt.xlabel('Ano')
    plt.ylabel('AUM (R$ Trilhões)')
    plt.grid(axis='y', linestyle='--', alpha=0.5)
    
    plt.savefig('output/08_aum_historico.png')
    plt.close()
    print("Gerado: output/08_aum_historico.png")

if __name__ == "__main__":
    plot()
