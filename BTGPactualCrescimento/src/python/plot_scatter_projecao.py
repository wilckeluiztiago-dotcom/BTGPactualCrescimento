import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('receita_media')
    
    plt.figure(figsize=(10, 6))
    sns.scatterplot(x='Ano', y='Valor', data=df, s=100, color='darkorange')
    
    plt.title('Dispersão da Projeção de Receita')
    plt.xlabel('Ano')
    plt.ylabel('Receita Estimada (Bi)')
    plt.grid(True)
    
    plt.savefig('output/20_scatter_projecao.png')
    plt.close()
    print("Gerado: output/20_scatter_projecao.png")

if __name__ == "__main__":
    plot()
