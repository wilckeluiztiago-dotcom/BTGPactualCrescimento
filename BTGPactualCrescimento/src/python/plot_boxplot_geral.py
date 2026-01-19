import matplotlib.pyplot as plt
import seaborn as sns
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    df_melt = df.melt(id_vars=['ano'], value_vars=['receita_bi', 'lucro_liq_bi'], var_name='Metrica', value_name='Valor')
    
    plt.figure(figsize=(10, 6))
    sns.boxplot(x='Metrica', y='Valor', data=df_melt)
    
    plt.title('Boxplot: Receita vs Lucro')
    plt.savefig('output/25_boxplot_geral.png')
    plt.close()
    print("Gerado: output/25_boxplot_geral.png")

if __name__ == "__main__":
    plot()
