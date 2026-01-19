import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='ano', y='roe_pct', data=df, marker='o', color='orange', linewidth=2.5)
    
    for x, y in zip(df['ano'], df['roe_pct']):
        plt.text(x, y+0.5, f'{y}%', ha='center')
    
    plt.title('Histórico de Return on Equity (ROE)')
    plt.xlabel('Ano')
    plt.ylabel('ROE (%)')
    plt.ylim(0, 30)
    plt.grid(True, linestyle='--', alpha=0.5)
    
    plt.savefig('output/09_roe_historico.png')
    plt.close()
    print("Gerado: output/09_roe_historico.png")

if __name__ == "__main__":
    plot()
