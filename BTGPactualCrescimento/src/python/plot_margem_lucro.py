import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    df['margem'] = (df['lucro_liq_bi'] / df['receita_bi']) * 100
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='ano', y='margem', data=df, marker='D', color='teal')
    
    plt.title('Evolução da Margem de Lucro Bruta')
    plt.xlabel('Ano')
    plt.ylabel('Margem (%)')
    plt.grid(True)
    
    plt.savefig('output/10_margem_lucro.png')
    plt.close()
    print("Gerado: output/10_margem_lucro.png")

if __name__ == "__main__":
    plot()
