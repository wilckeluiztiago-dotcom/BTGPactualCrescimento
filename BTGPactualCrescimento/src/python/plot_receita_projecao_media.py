import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('receita_media')
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='Ano', y='Valor', data=df, marker='o', color='blue', label='Projeção Média')
    
    plt.title('Projeção de Receita Média (2025-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Receita (R$ Bilhões)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    plt.savefig('output/02_receita_projecao_media.png')
    plt.close()
    print("Gerado: output/02_receita_projecao_media.png")

if __name__ == "__main__":
    plot()
