import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('receita_otimista')
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='Ano', y='Valor', data=df, marker='o', color='green', label='Cenário Otimista')
    
    plt.title('Projeção de Receita Otimista (2025-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Receita (R$ Bilhões)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    plt.savefig('output/03_receita_projecao_otimista.png')
    plt.close()
    print("Gerado: output/03_receita_projecao_otimista.png")

if __name__ == "__main__":
    plot()
