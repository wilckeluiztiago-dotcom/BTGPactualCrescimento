module mod_estatistica_descritiva
   use mod_constantes
   implicit none

   public :: calcular_media, calcular_variancia, calcular_skewness, calcular_kurtosis

contains

   function calcular_media(dados, n) result(media)
      real(dp), dimension(:), intent(in) :: dados
      integer, intent(in) :: n
      real(dp) :: media
      integer :: i

      media = 0.0_dp
      if (n <= 0) return

      do i = 1, n
         media = media + dados(i)
      end do
      media = media / real(n, dp)
   end function calcular_media

   function calcular_variancia(dados, n, media_in) result(variancia)
      real(dp), dimension(:), intent(in) :: dados
      integer, intent(in) :: n
      real(dp), intent(in), optional :: media_in
      real(dp) :: variancia, media_local
      integer :: i

      if (n <= 1) then
         variancia = 0.0_dp
         return
      end if

      if (present(media_in)) then
         media_local = media_in
      else
         media_local = calcular_media(dados, n)
      end if

      variancia = 0.0_dp
      do i = 1, n
         variancia = variancia + (dados(i) - media_local)**2
      end do
      variancia = variancia / real(n - 1, dp)
   end function calcular_variancia

   function calcular_skewness(dados, n, media_in, sd_in) result(skew)
      real(dp), dimension(:), intent(in) :: dados
      integer, intent(in) :: n
      real(dp), intent(in), optional :: media_in, sd_in
      real(dp) :: skew, m, s, sum_cube
      integer :: i

      if (n <= 2) then
         skew = 0.0_dp
         return
      end if

      if (present(media_in)) then
         m = media_in
      else
         m = calcular_media(dados, n)
      end if

      if (present(sd_in)) then
         s = sd_in
      else
         s = sqrt(calcular_variancia(dados, n, m))
      end if

      sum_cube = 0.0_dp
      do i = 1, n
         sum_cube = sum_cube + ((dados(i) - m)/s)**3
      end do

      skew = (real(n, dp)/real((n-1)*(n-2), dp)) * sum_cube
   end function calcular_skewness

   function calcular_kurtosis(dados, n, media_in, sd_in) result(kurt)
      real(dp), dimension(:), intent(in) :: dados
      integer, intent(in) :: n
      real(dp), intent(in), optional :: media_in, sd_in
      real(dp) :: kurt, m, s, sum_quad
      integer :: i
      real(dp) :: term1, term2

      if (n <= 3) then
         kurt = 0.0_dp
         return
      end if

      if (present(media_in)) then
         m = media_in
      else
         m = calcular_media(dados, n)
      end if

      if (present(sd_in)) then
         s = sd_in
      else
         s = sqrt(calcular_variancia(dados, n, m))
      end if

      sum_quad = 0.0_dp
      do i = 1, n
         sum_quad = sum_quad + ((dados(i) - m)/s)**4
      end do

      term1 = (real(n*(n+1), dp) / real((n-1)*(n-2)*(n-3), dp)) * sum_quad
      term2 = (real(3*(n-1)**2, dp) / real((n-2)*(n-3), dp))

      kurt = term1 - term2 ! Excess kurtosis
   end function calcular_kurtosis

end module mod_estatistica_descritiva
