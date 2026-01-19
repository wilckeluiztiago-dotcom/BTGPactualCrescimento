import matplotlib.pyplot as plt
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    # Volatilidade: desvio padrao movel (janela 2)
    rolling_std = df['receita_bi'].rolling(window=2).std()
    
    plt.figure(figsize=(10, 6))
    plt.plot(df['ano'], rolling_std, marker='o', color='purple')
    
    plt.title('Volatilidade Móvel da Receita (Janela 2 Anos)')
    plt.xlabel('Ano')
    plt.ylabel('Desvio Padrão')
    plt.grid(True)
    
    plt.savefig('output/28_volatilidade_rolling.png')
    plt.close()
    print("Gerado: output/28_volatilidade_rolling.png")

if __name__ == "__main__":
    plot()
