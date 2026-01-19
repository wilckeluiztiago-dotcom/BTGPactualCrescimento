module mod_regressao
   use mod_constantes
   implicit none

   public :: regressao_linear_simples

contains

   subroutine regressao_linear_simples(x, y, n, alpha, beta, r_squared)
      real(dp), dimension(:), intent(in) :: x, y
      integer, intent(in) :: n
      real(dp), intent(out) :: alpha, beta, r_squared

      real(dp) :: sum_x, sum_y, sum_xy, sum_xx, sum_yy, mean_x, mean_y
      real(dp) :: ss_tot, ss_res, y_pred
      integer :: i

      sum_x = 0.0_dp
      sum_y = 0.0_dp
      sum_xy = 0.0_dp
      sum_xx = 0.0_dp
      sum_yy = 0.0_dp

      do i = 1, n
         sum_x = sum_x + x(i)
         sum_y = sum_y + y(i)
         sum_xy = sum_xy + x(i) * y(i)
         sum_xx = sum_xx + x(i) * x(i)
         sum_yy = sum_yy + y(i) * y(i)
      end do

      mean_x = sum_x / real(n, dp)
      mean_y = sum_y / real(n, dp)

      beta = (real(n, dp) * sum_xy - sum_x * sum_y) / (real(n, dp) * sum_xx - sum_x * sum_x)
      alpha = mean_y - beta * mean_x

      ! R-squared
      ss_tot = 0.0_dp
      ss_res = 0.0_dp
      do i = 1, n
         y_pred = alpha + beta * x(i)
         ss_tot = ss_tot + (y(i) - mean_y)**2
         ss_res = ss_res + (y(i) - y_pred)**2
      end do

      if (ss_tot > 0.0_dp) then
         r_squared = 1.0_dp - (ss_res / ss_tot)
      else
         r_squared = 0.0_dp
      end if

   end subroutine regressao_linear_simples

end module mod_regressao
