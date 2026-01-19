import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('lucro_linear')
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='Ano', y='Valor', data=df, marker='s', color='#800080', label='Projeção Linear')
    
    plt.title('Projeção de Lucro Líquido (2025-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Lucro (R$ Bilhões)')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.legend()
    
    plt.savefig('output/07_lucro_projecao.png')
    plt.close()
    print("Gerado: output/07_lucro_projecao.png")

if __name__ == "__main__":
    plot()
