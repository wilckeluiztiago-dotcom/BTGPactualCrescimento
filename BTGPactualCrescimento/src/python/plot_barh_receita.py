import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='receita_bi', y='ano', data=df, orient='h', palette='cool')
    
    plt.title('Receita Anual (Gráfico de Barras Horizontais)')
    plt.xlabel('Receita (Bi)')
    plt.ylabel('Ano')
    
    plt.savefig('output/19_barh_receita.png')
    plt.close()
    print("Gerado: output/19_barh_receita.png")

if __name__ == "__main__":
    plot()
