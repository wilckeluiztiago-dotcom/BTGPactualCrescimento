import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(8, 6))
    sns.regplot(x='receita_bi', y='lucro_liq_bi', data=df)
    
    plt.title('Correlação: Receita vs Lucro Líquido')
    plt.xlabel('Receita (Bi)')
    plt.ylabel('Lucro (Bi)')
    
    plt.savefig('output/14_corr_receita_lucro.png')
    plt.close()
    print("Gerado: output/14_corr_receita_lucro.png")

if __name__ == "__main__":
    plot()
