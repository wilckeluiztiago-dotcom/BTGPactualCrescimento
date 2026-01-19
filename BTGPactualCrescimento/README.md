# Projeto de Modelagem Financeira Avançada: BTG Pactual (2020-2030)

## Autor
**Luiz Tiago Wilcke**

## Visão Geral
Este projeto implementa um sistema de modelagem financeira híbrida (Python + Fortran) para analisar o crescimento histórico do banco BTG Pactual (2020-2024) e projetar cenários futuros até 2030. O sistema utiliza métodos estatísticos avançados, incluindo Simulação de Monte Carlo, Movimento Browniano Geométrico e Modelos de Volatilidade Estocástica.

## Estrutura do Projeto
O projeto é composto por **43 módulos** distintos:
- **Núcleo Matemático (Fortran)**: 11 módulos responsáveis pelos cálculos pesados, estatística descritiva e simulações estocásticas de alta performance.
- **Camada de Visualização (Python)**: 30 módulos de geração de gráficos e orquestração, utilizando bibliotecas como Pandas, Seaborn e Matplotlib.
- **Dados**: Histórico real coletado e projeções geradas.

## Funcionalidades Principais
1. **Análise Histórica**: Processamento de dados de Receita, Lucro Líquido, AUM e ROE.
2. **Projeções Estocásticas**:
   - **Receita**: Simulação via Movimento Browniano Geométrico (GBM).
   - **Risco**: Cálculo de VaR e Expected Shortfall.
   - **Incerteza**: Cones de probabilidade para cenários otimistas e pessimistas.
3. **Visualização**: 30 gráficos detalhados cobrindo distribuições, tendências, correlações e projeções.

## Como Executar

### Pré-requisitos
- Compilador Fortran (`gfortran`)
- Python 3.x
- Bibliotecas: `pandas`, `matplotlib`, `seaborn`, `scipy`

### Passos
1. **Compilar o Núcleo Fortran**:
   ```bash
   gfortran -o src/fortran/btg_sim src/fortran/*.f90
   ```
2. **Executar a Simulação**:
   ```bash
   ./src/fortran/btg_sim
   ```
   Isso gerará os arquivos CSV na pasta `output/`.

3. **Gerar os Gráficos**:
   ```bash
   python3 src/python/main_plotter.py
   ```
   Isso executará todos os 30 scripts de plotagem.

## Resultados
Os resultados gráficos são salvos na pasta `output/` e incluem:
- Projeções de Receita e Lucro (2025-2030)
- Histogramas e Distribuições KDE
- Gráficos de Correlação e Heatmaps
- Análise de Risco e Volatilidade
- Dashboards Resumidos

---
*Desenvolvido com foco em Estatística Avançada e Computação Científica.*
