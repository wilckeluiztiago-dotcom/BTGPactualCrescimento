import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    df['cresc_receita'] = df['receita_bi'].pct_change() * 100
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='ano', y='cresc_receita', data=df, palette='summer')
    
    plt.title('Crescimento Anual da Receita (%)')
    plt.xlabel('Ano')
    plt.ylabel('Crescimento (%)')
    plt.axhline(0, color='black', linewidth=0.8)
    
    plt.savefig('output/11_crescimento_receita.png')
    plt.close()
    print("Gerado: output/11_crescimento_receita.png")

if __name__ == "__main__":
    plot()
