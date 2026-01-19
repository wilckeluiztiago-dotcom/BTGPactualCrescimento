module mod_series_temporais
   use mod_constantes
   implicit none

   public :: calcular_retornos_log, diferenciar_serie

contains

   subroutine calcular_retornos_log(precos, n, retornos)
      real(dp), dimension(:), intent(in) :: precos
      integer, intent(in) :: n
      real(dp), dimension(:), intent(out) :: retornos
      integer :: i

      if (n < 2) return

      do i = 1, n-1
         retornos(i) = log(precos(i+1) / precos(i))
      end do
   end subroutine calcular_retornos_log

   subroutine diferenciar_serie(serie, n, diff_serie)
      real(dp), dimension(:), intent(in) :: serie
      integer, intent(in) :: n
      real(dp), dimension(:), intent(out) :: diff_serie
      integer :: i

      if (n < 2) return

      do i = 1, n-1
         diff_serie(i) = serie(i+1) - serie(i)
      end do
   end subroutine diferenciar_serie

end module mod_series_temporais
