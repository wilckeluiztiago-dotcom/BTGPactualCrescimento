import matplotlib.pyplot as plt
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('lucro_linear')
    # Criar um cenario alternativo de lucro (+10%)
    df['lucro_otimista'] = df['Valor'] * 1.1
    
    plt.figure(figsize=(10, 6))
    plt.plot(df['Ano'], df['Valor'], label='Linear')
    plt.plot(df['Ano'], df['lucro_otimista'], label='Linear +10% (Simulado)', linestyle='--')
    
    plt.title('Comparativo de Cenários de Lucro')
    plt.xlabel('Ano')
    plt.ylabel('Lucro (Bi)')
    plt.legend()
    plt.grid(True)
    
    plt.savefig('output/29_projecao_comparativo_lucro.png')
    plt.close()
    print("Gerado: output/29_projecao_comparativo_lucro.png")

if __name__ == "__main__":
    plot()
