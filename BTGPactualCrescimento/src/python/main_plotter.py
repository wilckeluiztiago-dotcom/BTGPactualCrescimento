import glob
import os
import subprocess
import time

def run_all_plots():
    plot_scripts = glob.glob('src/python/plot_*.py')
    plot_scripts.sort()
    
    print(f"Encontrados {len(plot_scripts)} scripts de plotagem.")
    
    sucessos = 0
    erros = 0
    
    for script in plot_scripts:
        print(f"Executando {script}...")
        try:
            # Adiciona o diretorio atual ao PYTHONPATH para que os scripts encontrem 'src'
            env = os.environ.copy()
            env['PYTHONPATH'] = os.getcwd()
            subprocess.run(['python3', script], check=True, env=env)
            sucessos += 1
        except subprocess.CalledProcessError as e:
            print(f"ERRO ao executar {script}: {e}")
            erros += 1
            
    print("-" * 30)
    print(f"Execucao concluida.")
    print(f"Sucessos: {sucessos}")
    print(f"Erros: {erros}")
    print(f"Total: {len(plot_scripts)}")

if __name__ == "__main__":
    run_all_plots()
