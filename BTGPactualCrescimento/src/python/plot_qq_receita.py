import matplotlib.pyplot as plt
import scipy.stats as stats
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(8, 6))
    stats.probplot(df['receita_bi'], dist="norm", plot=plt)
    
    plt.title('Q-Q Plot da Receita (Teste de Normalidade)')
    
    plt.savefig('output/24_qq_receita.png')
    plt.close()
    print("Gerado: output/24_qq_receita.png")

if __name__ == "__main__":
    plot()
