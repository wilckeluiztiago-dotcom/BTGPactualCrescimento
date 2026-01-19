module mod_random_generator
   use mod_constantes
   implicit none

   public :: box_muller

contains

   subroutine box_muller(val1, val2)
      real(dp), intent(out) :: val1, val2
      real(dp) :: u1, u2, r, theta

      call random_number(u1)
      call random_number(u2)

      r = sqrt(-2.0_dp * log(u1))
      theta = 2.0_dp * pi * u2

      val1 = r * cos(theta)
      val2 = r * sin(theta)
   end subroutine box_muller

end module mod_random_generator
