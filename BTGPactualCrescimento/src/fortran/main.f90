program main
   use mod_constantes
   use mod_util_io
   use mod_estatistica_descritiva
   use mod_analise_crescimento
   implicit none

   integer, allocatable :: anos(:)
   real(dp), allocatable :: receita(:), lucro(:), aum(:), roe(:)
   integer :: n_registros, i

   real(dp), allocatable :: proj_receita_m(:), proj_receita_o(:), proj_receita_p(:)
   real(dp), allocatable :: proj_lucro(:)

   print *, "Iniciando Simulacao BTG Pactual - Nucleo Fortran"

   ! 1. Ler dados historicos
   call ler_csv_historico("data/historico_btg.csv", anos, receita, lucro, aum, roe, n_registros)

   ! EXPORTAR DADOS VERIFICADOS PELO FORTRAN
   call salvar_dados_historicos_processados("output/fortran_historico.csv", anos, receita, lucro, aum, roe, n_registros)

   ! 2. Calcular estatisticas basicas
   print *, "Media Receita (Bi): ", calcular_media(receita, n_registros)
   print *, "Var Receita: ", calcular_variancia(receita, n_registros)

   ! 3. Projetar Receita (Monte Carlo GBM)
   allocate(proj_receita_m(max_anos_projecao))
   allocate(proj_receita_o(max_anos_projecao))
   allocate(proj_receita_p(max_anos_projecao))

   calL projetar_receita_gbm(receita, n_registros, max_anos_projecao, proj_receita_m, proj_receita_o, proj_receita_p)

   call salvar_resultados("output/projecao_receita_media.csv", proj_receita_m, max_anos_projecao)
   call salvar_resultados("output/projecao_receita_otimista.csv", proj_receita_o, max_anos_projecao)
   call salvar_resultados("output/projecao_receita_pessimista.csv", proj_receita_p, max_anos_projecao)

   ! 4. Projetar Lucro (Regressao Linear)
   allocate(proj_lucro(max_anos_projecao))
   call projetar_lucro_linear(anos, lucro, n_registros, max_anos_projecao, proj_lucro)
   call salvar_resultados("output/projecao_lucro_linear.csv", proj_lucro, max_anos_projecao)

   print *, "Simulacoes concluidas. Resultados salvos em output/"

end program main
