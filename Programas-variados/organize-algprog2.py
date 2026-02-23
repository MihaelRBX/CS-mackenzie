import os
import shutil


def organizar_arquivos(diretorio):
   
    arquivos = os.listdir(diretorio)
    
    for arquivo in arquivos:
        if arquivo.endswith('.c'):
            
            numero_lab = arquivo.split('-')[0].split('_')[-1].replace('ex', '').strip('0')
            
            subpasta = f'LAB {numero_lab}'
            
            caminho_subpasta = os.path.join(diretorio, subpasta)
            
            if not os.path.exists(caminho_subpasta):
                os.makedirs(caminho_subpasta)
            
            shutil.move(os.path.join(diretorio, arquivo), os.path.join(caminho_subpasta, arquivo))

if __name__ == "__main__":
    diretorio = '/Users/carlotamichele/Desktop/Alg e prog 2'  
    organizar_arquivos(diretorio)
    print("Arquivos organizados com sucesso!")

