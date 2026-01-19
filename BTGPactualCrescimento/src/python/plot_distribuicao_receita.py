import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    sns.kdeplot(data=df['receita_bi'], fill=True, color='purple')
    
    plt.title('Densidade de Distribuição da Receita Histórica')
    plt.xlabel('Receita (R$ Bilhões)')
    plt.ylabel('Densidade')
    
    plt.savefig('output/13_distribuicao_receita_kde.png')
    plt.close()
    print("Gerado: output/13_distribuicao_receita_kde.png")

if __name__ == "__main__":
    try:
        plot()
    except Exception as e:
        print(f"Erro ao gerar grafico 13: {e}")
