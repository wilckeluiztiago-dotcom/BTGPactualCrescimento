module mod_heston
   use mod_constantes
   use mod_random_generator
   implicit none

   public :: simular_heston

contains

   subroutine simular_heston(S0, v0, mu, kappa, theta, sigma_v, rho, dt, n_passos, caminho_S, caminho_v)
      real(dp), intent(in) :: S0, v0, mu, kappa, theta, sigma_v, rho, dt
      integer, intent(in) :: n_passos
      real(dp), dimension(:), intent(out) :: caminho_S, caminho_v

      real(dp) :: z1, z2, z_S, z_v
      real(dp) :: S_curr, v_curr
      integer :: i

      caminho_S(1) = S0
      caminho_v(1) = v0

      S_curr = S0
      v_curr = v0

      do i = 2, n_passos
         call box_muller(z1, z2)
         z_S = z1
         z_v = rho * z1 + sqrt(1.0_dp - rho**2) * z2

         ! Euler-Maruyama discretization
         ! dv = kappa(theta - v)dt + sigma_v * sqrt(v) * dW_v
         ! dS = mu * S * dt + sqrt(v) * S * dW_S

         v_curr = max(v_curr + kappa * (theta - v_curr) * dt + sigma_v * sqrt(max(v_curr, 0.0_dp)) * sqrt(dt) * z_v, 0.0_dp)
         S_curr = S_curr + mu * S_curr * dt + sqrt(max(v_curr, 0.0_dp)) * S_curr * sqrt(dt) * z_S

         caminho_S(i) = S_curr
         caminho_v(i) = v_curr
      end do

   end subroutine simular_heston

end module mod_heston
