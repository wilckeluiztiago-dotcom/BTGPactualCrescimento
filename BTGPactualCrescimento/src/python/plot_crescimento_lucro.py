import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    df['cresc_lucro'] = df['lucro_liq_bi'].pct_change() * 100
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='ano', y='cresc_lucro', data=df, palette='autumn')
    
    plt.title('Crescimento Anual do Lucro (%)')
    plt.xlabel('Ano')
    plt.ylabel('Crescimento (%)')
    plt.axhline(0, color='black', linewidth=0.8)
    
    plt.savefig('output/12_crescimento_lucro.png')
    plt.close()
    print("Gerado: output/12_crescimento_lucro.png")

if __name__ == "__main__":
    plot()
