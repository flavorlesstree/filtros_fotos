from pathlib import Path
from PIL import Image

class Imagem:
    def __init__(self, caminho: str):
        self.caminho = Path(caminho)

    def carregar(self):
        if not self.caminho.exists() or not self.caminho.is_file():
            raise FileNotFoundError(f"Arquivo não encontrado: {self.caminho}")
        
        if self.caminho.suffix.lower() not in (".jpg", ".png"):
            raise ValueError("Formato inválido! Apenas arquivos .jpg ou .png são permitidos.")
        
        return Image.open(self.caminho)
