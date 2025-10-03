import os
import shutil

pasta_origem = 'pasta a organizar'

categorias = {
    "imagens": [".jpg", ".jpeg", ".png", ".gif"],
    "documentos": [".pdf", ".docx", ".txt", ".xlsx"],
    "vídeos": [".mp4", ".avi", ".mov"],
    "áudios": [".mp3", ".wav"],
}

for arquivo in os.listdir(pasta_origem):
    caminho_arquivo = os.path.join(pasta_origem, arquivo)

    if os.path.isfile(caminho_arquivo):  
        _, extensao = os.path.splitext(arquivo)

        movido = False
        for categoria, extensoes in categorias.items():
            if extensao.lower() in extensoes:
                pasta_destino = os.path.join(pasta_origem, categoria)
                os.makedirs(pasta_destino, exist_ok=True) 
                shutil.move(caminho_arquivo, pasta_destino)
                print(f"Movido: {arquivo} → {categoria}")
                movido = True
                break

        if not movido:  # se não achou categoria
            pasta_destino = os.path.join(pasta_origem, "outros")
            os.makedirs(pasta_destino, exist_ok=True)
            shutil.move(caminho_arquivo, pasta_destino)
            print(f"Movido: {arquivo} → outros")
