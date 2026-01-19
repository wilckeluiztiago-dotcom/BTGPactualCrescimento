# Relatório Analítico de Crescimento: BTG Pactual (2025-2030)

## 1. Resumo Executivo
Este relatório apresenta os resultados numéricos da simulação estocástica realizada via **Fortran Core**. O modelo projeta um crescimento sustentado para o BTG Pactual na próxima década, baseado em dados históricos de 2020 a 2024.

## 2. Dados Históricos Consolidados (2020-2024)
A base de dados processada revelou uma tendência de alta robusta:

| Ano | Receita (R$ Bi) | Lucro Líquido (R$ Bi) | AUM (R$ Tri) | ROE (%) |
|-----|-----------------|-----------------------|--------------|---------|
| 2020 | 9.30 | 4.05 | 0.377 | 19.1% |
| 2021 | 13.90 | 6.49 | 0.980 | 20.3% |
| 2022 | 17.20 | 8.30 | 1.300 | 20.8% |
| 2023 | 21.60 | 10.40 | 1.600 | 22.7% |
| 2024 | 34.73 | 11.79 | 2.150 | 22.9% |

## 3. Projeções de Cenário (2030)

### 3.1 Receita Total
Utilizando Simulação de Monte Carlo (GBM) com 10.000 iterações:

- **Cenário Base (Média)**: R$ 157.32 Bilhões
  - Crescimento Estimado (CAGR 24-30): **28.63% a.a.**
- **Cenário Otimista**: R$ 188.79 Bilhões
- **Cenário Pessimista**: R$ 125.86 Bilhões

### 3.2 Lucro Líquido
Projeção via Regressão Linear Ajustada:
- **Lucro Projetado 2030**: R$ 31.47 Bilhões

## 4. Análise de Risco e Volatilidade
A volatilidade implícita no modelo sugere que, embora a tendência seja positiva, existem desvios padrão significativos capturados pelo "Cone de Incerteza" (ver Gráfico 23). O modelo Heston aplicado indica flutuações de curto prazo que estabilizam no longo prazo.

## 5. Conclusão Matemática
O modelo aponta para uma **duplicação potencial** do tamanho do banco em termos de receita até 2030 no cenário base, mantendo margens de lucro consistentes com o histórico recente.

---
*Gerado automaticamente pelo Módulo de Relatórios Python (`src/python/gerar_relatorio.py`)*
