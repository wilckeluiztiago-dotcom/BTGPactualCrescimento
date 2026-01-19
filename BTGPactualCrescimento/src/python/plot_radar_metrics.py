import matplotlib.pyplot as plt
import numpy as np
from src.python.data_loader import carregar_dados_historicos

def plot():
    df = carregar_dados_historicos()
    # Pegar ultimo ano (2024) e normalizar para caber no radar
    last_row = df.iloc[-1]
    
    categories = ['Receita', 'Lucro', 'AUM', 'ROE']
    # Normalizacao "dummy" para escala 0-1 (dividir pelo max do historico)
    values = [
        last_row['receita_bi'] / df['receita_bi'].max(),
        last_row['lucro_liq_bi'] / df['lucro_liq_bi'].max(),
        last_row['aum_tri'] / df['aum_tri'].max(),
        last_row['roe_pct'] / df['roe_pct'].max()
    ]
    
    N = len(categories)
    angles = [n / float(N) * 2 * np.pi for n in range(N)]
    values += values[:1]
    angles += angles[:1]
    
    plt.figure(figsize=(6, 6))
    ax = plt.subplot(111, polar=True)
    
    ax.set_theta_offset(np.pi / 2)
    ax.set_theta_direction(-1)
    
    plt.xticks(angles[:-1], categories)
    ax.plot(angles, values, linewidth=1, linestyle='solid')
    ax.fill(angles, values, 'b', alpha=0.1)
    
    plt.title('Radar Chart: Métricas 2024 (Normalizado)')
    plt.savefig('output/27_radar_metrics.png')
    plt.close()
    print("Gerado: output/27_radar_metrics.png")

if __name__ == "__main__":
    plot()
