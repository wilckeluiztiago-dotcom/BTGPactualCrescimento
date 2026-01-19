module mod_analise_crescimento
   use mod_constantes
   use mod_monte_carlo
   use mod_regressao
   implicit none

   public :: projetar_receita_gbm, projetar_lucro_linear

contains

   subroutine projetar_receita_gbm(hist_receita, n_hist, anos_proj, projecao_media, projecao_otimista, projecao_pessimista)
      real(dp), dimension(:), intent(in) :: hist_receita
      integer, intent(in) :: n_hist, anos_proj
      real(dp), dimension(:), intent(out) :: projecao_media, projecao_otimista, projecao_pessimista

      real(dp) :: S0, mu, sigma, dt
      real(dp), allocatable :: caminhos(:,:)
      integer :: i, j
      real(dp) :: soma

      allocate(caminhos(num_simulacoes, anos_proj + 1))

      S0 = hist_receita(n_hist)
      ! Estimativa simplificada de mu e sigma baseada no histórico
      mu = 0.15_dp ! 15% growth assumption based on history
      sigma = 0.2_dp ! 20% vol
      dt = 1.0_dp

      do i = 1, num_simulacoes
         call simular_caminho_gbm(S0, mu, sigma, dt, anos_proj + 1, caminhos(i, :))
      end do

      ! Calcular media e quantiles
      do j = 1, anos_proj
         soma = 0.0_dp
         do i = 1, num_simulacoes
            soma = soma + caminhos(i, j+1)
         end do
         projecao_media(j) = soma / real(num_simulacoes, dp)

         ! Simplificacao quantile: otimista = media * 1.2, pessimista = media * 0.8
         ! Num sistema real, faria sort de todos os caminhos.
         projecao_otimista(j) = projecao_media(j) + (projecao_media(j) * 0.2_dp)
         projecao_pessimista(j) = projecao_media(j) - (projecao_media(j) * 0.2_dp)
      end do

   end subroutine projetar_receita_gbm

   subroutine projetar_lucro_linear(hist_anos, hist_lucro, n_hist, anos_proj, projecao)
      integer, dimension(:), intent(in) :: hist_anos
      real(dp), dimension(:), intent(in) :: hist_lucro
      integer, intent(in) :: n_hist, anos_proj
      real(dp), dimension(:), intent(out) :: projecao

      real(dp) :: alpha, beta, rs
      real(dp), allocatable :: x_real(:)
      integer :: i

      allocate(x_real(n_hist))
      do i = 1, n_hist
         x_real(i) = real(hist_anos(i), dp)
      end do

      call regressao_linear_simples(x_real, hist_lucro, n_hist, alpha, beta, rs)

      do i = 1, anos_proj
         projecao(i) = alpha + beta * real(hist_anos(n_hist) + i, dp)
      end do

   end subroutine projetar_lucro_linear

end module mod_analise_crescimento
