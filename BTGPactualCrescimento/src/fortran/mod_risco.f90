module mod_risco
   use mod_constantes
   use mod_estatistica_descritiva
   implicit none

   public :: calcular_var_historico, calcular_expected_shortfall

contains

   function calcular_var_historico(retornos, n, confianca) result(var_val)
      real(dp), dimension(:), intent(in) :: retornos
      integer, intent(in) :: n
      real(dp), intent(in) :: confianca
      real(dp) :: var_val

      real(dp), allocatable :: temp_arr(:)
      integer :: indice

      allocate(temp_arr(n))
      temp_arr = retornos

      ! Simple bubble sort for quantile (inefficient but safe for small arrays, replace with quicksort if needed)
      call sort_array(temp_arr, n)

      indice = int((1.0_dp - confianca) * real(n, dp))
      if (indice < 1) indice = 1

      var_val = abs(temp_arr(indice))

   end function calcular_var_historico

   function calcular_expected_shortfall(retornos, n, confianca) result(es_val)
      real(dp), dimension(:), intent(in) :: retornos
      integer, intent(in) :: n
      real(dp), intent(in) :: confianca
      real(dp) :: es_val

      real(dp), allocatable :: temp_arr(:)
      integer :: indice, i
      real(dp) :: sum_loss

      allocate(temp_arr(n))
      temp_arr = retornos
      call sort_array(temp_arr, n)

      indice = int((1.0_dp - confianca) * real(n, dp))
      if (indice < 1) indice = 1

      sum_loss = 0.0_dp
      do i = 1, indice
         sum_loss = sum_loss + temp_arr(i)
      end do

      es_val = abs(sum_loss / real(indice, dp))

   end function calcular_expected_shortfall

   subroutine sort_array(arr, n)
      real(dp), dimension(:), intent(inout) :: arr
      integer, intent(in) :: n
      integer :: i, j
      real(dp) :: temp

      do i = 1, n-1
         do j = i+1, n
            if (arr(j) < arr(i)) then
               temp = arr(i)
               arr(i) = arr(j)
               arr(j) = temp
            end if
         end do
      end do
   end subroutine sort_array

end module mod_risco
