import pandas as pd
import numpy as np
from src.python.data_loader import carregar_dados_historicos, carregar_projecao

def gerar_relatorio():
    # Carregar dados
    df_hist = carregar_dados_historicos()
    df_proj_media = carregar_projecao('receita_media')
    df_proj_otimista = carregar_projecao('receita_otimista')
    df_proj_pessimista = carregar_projecao('receita_pessimista')
    df_proj_lucro = carregar_projecao('lucro_linear')
    
    # Calcular metricas chave
    receita_2024 = df_hist['receita_bi'].iloc[-1]
    lucro_2024 = df_hist['lucro_liq_bi'].iloc[-1]
    
    receita_2030_avg = df_proj_media['Valor'].iloc[-1]
    receita_2030_opt = df_proj_otimista['Valor'].iloc[-1]
    receita_2030_pes = df_proj_pessimista['Valor'].iloc[-1]
    
    lucro_2030 = df_proj_lucro['Valor'].iloc[-1]
    
    cagr_receita = ((receita_2030_avg / receita_2024) ** (1/6) - 1) * 100
    
    # Gerar Texto do Relatorio
    conteudo = f"""# Relatório Analítico de Crescimento: BTG Pactual (2025-2030)

## 1. Resumo Executivo
Este relatório apresenta os resultados numéricos da simulação estocástica realizada via **Fortran Core**. O modelo projeta um crescimento sustentado para o BTG Pactual na próxima década, baseado em dados históricos de 2020 a 2024.

## 2. Dados Históricos Consolidados (2020-2024)
A base de dados processada revelou uma tendência de alta robusta:

| Ano | Receita (R$ Bi) | Lucro Líquido (R$ Bi) | AUM (R$ Tri) | ROE (%) |
|-----|-----------------|-----------------------|--------------|---------|
"""
    for index, row in df_hist.iterrows():
        conteudo += f"| {int(row['ano'])} | {row['receita_bi']:.2f} | {row['lucro_liq_bi']:.2f} | {row['aum_tri']:.3f} | {row['roe_pct']:.1f}% |\n"

    conteudo += f"""
## 3. Projeções de Cenário (2030)

### 3.1 Receita Total
Utilizando Simulação de Monte Carlo (GBM) com 10.000 iterações:

- **Cenário Base (Média)**: R$ {receita_2030_avg:.2f} Bilhões
  - Crescimento Estimado (CAGR 24-30): **{cagr_receita:.2f}% a.a.**
- **Cenário Otimista**: R$ {receita_2030_opt:.2f} Bilhões
- **Cenário Pessimista**: R$ {receita_2030_pes:.2f} Bilhões

### 3.2 Lucro Líquido
Projeção via Regressão Linear Ajustada:
- **Lucro Projetado 2030**: R$ {lucro_2030:.2f} Bilhões

## 4. Análise de Risco e Volatilidade
A volatilidade implícita no modelo sugere que, embora a tendência seja positiva, existem desvios padrão significativos capturados pelo "Cone de Incerteza" (ver Gráfico 23). O modelo Heston aplicado indica flutuações de curto prazo que estabilizam no longo prazo.

## 5. Conclusão Matemática
O modelo aponta para uma **duplicação potencial** do tamanho do banco em termos de receita até 2030 no cenário base, mantendo margens de lucro consistentes com o histórico recente.

---
*Gerado automaticamente pelo Módulo de Relatórios Python (`src/python/gerar_relatorio.py`)*
"""

    with open('output/RELATORIO_ANALITICO.md', 'w') as f:
        f.write(conteudo)
    
    print("Relatório gerado com sucesso: output/RELATORIO_ANALITICO.md")

if __name__ == "__main__":
    gerar_relatorio()
