module mod_util_io
   use mod_constantes
   implicit none

   private
   public :: ler_csv_historico, salvar_resultados, salvar_dados_historicos_processados

contains

   subroutine salvar_dados_historicos_processados(arquivo, anos, receita, lucro, aum, roe, n)
      character(len=*), intent(in) :: arquivo
      integer, dimension(:), intent(in) :: anos
      real(dp), dimension(:), intent(in) :: receita, lucro, aum, roe
      integer, intent(in) :: n
      integer :: i, unit_num

      open(newunit=unit_num, file=arquivo, status='replace', action='write')
      write(unit_num, '(A)') "ano,receita_bi,lucro_liq_bi,aum_tri,roe_pct"

      do i = 1, n
         write(unit_num, '(I0,A,F10.4,A,F10.4,A,F10.4,A,F10.4)') &
            anos(i), ",", receita(i), ",", lucro(i), ",", aum(i), ",", roe(i)
      end do
      close(unit_num)
      print *, "Dados historicos processados salvos em: ", arquivo
   end subroutine salvar_dados_historicos_processados

   subroutine ler_csv_historico(arquivo, anos, receita, lucro, aum, roe, n_registros)
      character(len=*), intent(in) :: arquivo
      integer, dimension(:), allocatable, intent(out) :: anos
      real(dp), dimension(:), allocatable, intent(out) :: receita, lucro, aum, roe
      integer, intent(out) :: n_registros

      integer :: i, unit_num, iostat, n_lines
      character(len=256) :: buffer
      real(dp) :: r, l, a, ro
      integer :: year

      ! Contar linhas primeiro
      open(newunit=unit_num, file=arquivo, status='old', action='read', iostat=iostat)
      if (iostat /= 0) then
         print *, "Erro ao abrir arquivo: ", arquivo
         return
      end if

      n_lines = 0
      read(unit_num, *) buffer ! Pular cabeçalho
      do
         read(unit_num, *, iostat=iostat) buffer
         if (iostat /= 0) exit
         n_lines = n_lines + 1
      end do
      close(unit_num)

      n_registros = n_lines

      ! Alocar arrays
      allocate(anos(n_registros))
      allocate(receita(n_registros))
      allocate(lucro(n_registros))
      allocate(aum(n_registros))
      allocate(roe(n_registros))

      ! Ler dados
      open(newunit=unit_num, file=arquivo, status='old', action='read')
      read(unit_num, *) buffer ! Pular cabeçalho

      do i = 1, n_registros
         ! O formato do arquivo é: ano,receita,lucro,aum,roe (CSV separado por virgula ou espaco dependendo do read default)
         ! Assumindo que o separador padrão do Fortran lida bem com virgulas se formatado corretamente ou replace
         ! Para simplificar, vamos ler com formato * assumindo que virgulas sao tratadas como separadores
         read(unit_num, *) anos(i), receita(i), lucro(i), aum(i), roe(i)
      end do
      close(unit_num)

      print *, "Dados lidos com sucesso. Registros: ", n_registros

   end subroutine ler_csv_historico

   subroutine salvar_resultados(arquivo, dados, tamanho)
      character(len=*), intent(in) :: arquivo
      real(dp), dimension(:), intent(in) :: dados
      integer, intent(in) :: tamanho
      integer :: i, unit_num

      open(newunit=unit_num, file=arquivo, status='replace', action='write')
      do i = 1, tamanho
         write(unit_num, *) i, dados(i)
      end do
      close(unit_num)
   end subroutine salvar_resultados

end module mod_util_io
