import requests
import mimetypes
from pathlib import Path
from urllib.parse import unquote, urlparse
import os

class Download:
    def __init__(self, pasta="Imagens"):
        self.pasta = Path(pasta)

    def baixar(self, URL: str, nome = None, pasta_path=None):
        headers = {
            "User-Agent": "Mozilla/5.0"
        }
        
        if pasta_path is None:
            pasta = self.pasta
        else:
            pasta = Path(pasta_path)
        
        #cria a pasta caso nao exista
        pasta.mkdir(parents=True, exist_ok=True)

        #baixar a imagem
        res = requests.get(URL, headers=headers, timeout=30)
        res.raise_for_status()

        #verifica se é imagem e a extensao
        tipo = res.headers.get("Content-type", "")
        
        if not tipo.startswith("image/"):
            raise ValueError(f"Conteúdo inesperado: {tipo}")

        extensao = mimetypes.guess_extension(tipo.split(";")[0])
        
        if extensao != ".jpg" and extensao != ".png" or extensao is None:
            raise ValueError(f"O tipo da imagem deve ser apenas .jpg ou .png")
        
        if nome is None:
            caminho = urlparse(URL).path 
            nome = Path(unquote(caminho)).name  # Decodifica %20, acentos etc.

        caminho = str(pasta) + '/' +  nome

        if not nome.endswith((".jpg", ".png")):
            caminho += extensao

        with open(caminho, "wb") as f:
            f.write(res.content)

        return caminho