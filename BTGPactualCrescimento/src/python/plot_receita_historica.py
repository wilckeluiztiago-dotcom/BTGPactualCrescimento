import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='ano', y='receita_bi', data=df, palette='viridis')
    
    plt.title('Histórico de Receita BTG Pactual (2020-2024)')
    plt.xlabel('Ano')
    plt.ylabel('Receita (R$ Bilhões)')
    plt.grid(axis='y', linestyle='--', alpha=0.7)
    
    plt.savefig('output/01_receita_historica.png')
    plt.close()
    print("Gerado: output/01_receita_historica.png")

if __name__ == "__main__":
    plot()
