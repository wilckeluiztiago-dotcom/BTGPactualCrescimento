import matplotlib.pyplot as plt
import pandas as pd
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    # Waterfall simplificado (mudança ano a ano)
    df['delta'] = df['receita_bi'].diff().fillna(df['receita_bi'].iloc[0])
    
    plt.figure(figsize=(10, 6))
    colors = ['green' if x >= 0 else 'red' for x in df['delta']]
    plt.bar(df['ano'].astype(str), df['delta'], color=colors)
    
    plt.title('Variação Anual da Receita (Waterfall Aproximado)')
    plt.xlabel('Ano')
    plt.ylabel('Variação (Bi)')
    plt.axhline(0, color='black')
    
    plt.savefig('output/22_waterfall_receita.png')
    plt.close()
    print("Gerado: output/22_waterfall_receita.png")

if __name__ == "__main__":
    plot()
