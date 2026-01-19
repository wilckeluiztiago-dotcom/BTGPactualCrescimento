import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_projecao

def plot():
    df_m = carregar_projecao('receita_media')
    df_o = carregar_projecao('receita_otimista')
    df_p = carregar_projecao('receita_pessimista')
    
    plt.figure(figsize=(10, 6))
    plt.plot(df_m['Ano'], df_m['Valor'], color='black', label='Média')
    plt.fill_between(df_m['Ano'], df_p['Valor'], df_o['Valor'], color='gray', alpha=0.5, label='Incerteza')
    
    plt.title('Cone de Incerteza da Receita')
    plt.xlabel('Ano')
    plt.ylabel('Receita (Bi)')
    plt.legend()
    
    plt.savefig('output/23_cone_incerteza.png')
    plt.close()
    print("Gerado: output/23_cone_incerteza.png")

if __name__ == "__main__":
    plot()
