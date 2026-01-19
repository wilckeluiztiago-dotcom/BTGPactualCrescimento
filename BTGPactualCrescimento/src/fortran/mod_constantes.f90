module mod_constantes
    implicit none
    
    ! Definição de precisão para dupla precisão (real*8)
    integer, parameter :: dp = selected_real_kind(15, 307)
    
    ! Constantes matemáticas e físicas
    real(dp), parameter :: pi = 3.14159265358979323846_dp
    real(dp), parameter :: e_euler = 2.71828182845904523536_dp
    
    ! Constantes do projeto
    integer, parameter :: max_anos_projecao = 10
    integer, parameter :: num_simulacoes = 10000
    
    ! String de autoria padrão
    character(len=100), parameter :: autor_info = "Luiz Tiago Wilcke, Estatistica Avancada"

end module mod_constantes
