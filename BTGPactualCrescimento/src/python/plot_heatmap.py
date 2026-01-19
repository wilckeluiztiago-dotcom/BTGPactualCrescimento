import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    corr = df[['receita_bi', 'lucro_liq_bi', 'aum_tri', 'roe_pct']].corr()
    
    plt.figure(figsize=(8, 6))
    sns.heatmap(corr, annot=True, cmap='coolwarm', vmin=-1, vmax=1)
    
    plt.title('Heatmap de Correlações')
    plt.savefig('output/26_heatmap.png')
    plt.close()
    print("Gerado: output/26_heatmap.png")

if __name__ == "__main__":
    plot()
