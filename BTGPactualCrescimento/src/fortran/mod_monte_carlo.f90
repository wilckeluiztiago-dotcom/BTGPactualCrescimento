module mod_monte_carlo
   use mod_constantes
   use mod_random_generator
   implicit none

   public :: simular_caminho_gbm

contains

   subroutine simular_caminho_gbm(S0, mu, sigma, dt, n_passos, caminho)
      real(dp), intent(in) :: S0, mu, sigma, dt
      integer, intent(in) :: n_passos
      real(dp), dimension(:), intent(out) :: caminho

      real(dp) :: drift, diffusion, z1, z2
      integer :: i

      caminho(1) = S0
      drift = (mu - 0.5_dp * sigma**2) * dt

      do i = 2, n_passos, 2
         call box_muller(z1, z2)
         diffusion = sigma * sqrt(dt)

         caminho(i) = caminho(i-1) * exp(drift + diffusion * z1)

         if (i + 1 <= n_passos) then
            caminho(i+1) = caminho(i) * exp(drift + diffusion * z2)
         end if
      end do

   end subroutine simular_caminho_gbm

end module mod_monte_carlo
