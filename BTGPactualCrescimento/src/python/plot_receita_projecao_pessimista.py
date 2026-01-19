import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('receita_pessimista')
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='Ano', y='Valor', data=df, marker='o', color='red', label='Cenário Pessimista')
    
    plt.title('Projeção de Receita Pessimista (2025-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Receita (R$ Bilhões)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    plt.savefig('output/04_receita_projecao_pessimista.png')
    plt.close()
    print("Gerado: output/04_receita_projecao_pessimista.png")

if __name__ == "__main__":
    plot()
