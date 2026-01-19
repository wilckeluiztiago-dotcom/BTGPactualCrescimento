import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    df['cresc_aum'] = df['aum_tri'].pct_change() * 100
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='ano', y='cresc_aum', data=df, marker='X', color='navy')
    
    plt.title('Taxa de Crescimento de AUM (%)')
    plt.xlabel('Ano')
    plt.ylabel('Crescimento (%)')
    plt.axhline(0, color='gray', linestyle='--')
    
    plt.savefig('output/17_crescimento_aum.png')
    plt.close()
    print("Gerado: output/17_crescimento_aum.png")

if __name__ == "__main__":
    plot()
