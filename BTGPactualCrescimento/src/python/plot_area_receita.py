import matplotlib.pyplot as plt
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    
    plt.figure(figsize=(10, 6))
    plt.fill_between(df['ano'], df['receita_bi'], color="skyblue", alpha=0.4)
    plt.plot(df['ano'], df['receita_bi'], color="Slateblue", alpha=0.6, linewidth=2)
    
    plt.title('Evolução da Receita (Área)')
    plt.xlabel('Ano')
    plt.ylabel('Receita (Bi)')
    
    plt.savefig('output/21_area_receita.png')
    plt.close()
    print("Gerado: output/21_area_receita.png")

if __name__ == "__main__":
    plot()
