import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('lucro_linear')
    df['acumulado'] = df['Valor'].cumsum()
    
    plt.figure(figsize=(10, 6))
    sns.barplot(x='Ano', y='acumulado', data=df, palette='Reds')
    
    plt.title('Projeção de Lucro Líquido Acumulado (2025-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Lucro Acumulado (R$ Bilhões)')
    
    plt.savefig('output/16_projecao_lucro_acumulado.png')
    plt.close()
    print("Gerado: output/16_projecao_lucro_acumulado.png")

if __name__ == "__main__":
    plot()
