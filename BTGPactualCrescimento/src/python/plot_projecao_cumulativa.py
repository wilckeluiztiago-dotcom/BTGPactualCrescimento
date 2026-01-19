import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df = carregar_projecao('receita_media')
    df['acumulado'] = df['Valor'].cumsum()
    
    plt.figure(figsize=(10, 6))
    sns.lineplot(x='Ano', y='acumulado', data=df, marker='o', color='brown')
    plt.fill_between(df['Ano'], df['acumulado'], color='brown', alpha=0.3)
    
    plt.title('Projeção de Receita Acumulada (2025-2030)')
    plt.xlabel('Ano')
    plt.ylabel('Receita Acumulada (R$ Bilhões)')
    
    plt.savefig('output/15_projecao_cumulativa_receita.png')
    plt.close()
    print("Gerado: output/15_projecao_cumulativa_receita.png")

if __name__ == "__main__":
    plot()
