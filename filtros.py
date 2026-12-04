from PIL import ImageOps, ImageFilter

class EscalaCinza:
    def aplicar(self, imagem):
        return ImageOps.grayscale(imagem)

class PretoBranco:
    def aplicar(self, imagem):
        # converte para cinza e aplica limiar (threshold) para ficar só preto ou branco puro
        cinza = ImageOps.grayscale(imagem)
        return cinza.point(lambda pixel: 255 if pixel > 128 else 0, mode="1")

class Cartoon:
    def aplicar(self, imagem):
        suave = imagem.convert("RGB").filter(ImageFilter.SMOOTH_MORE)
        return suave.filter(ImageFilter.EDGE_ENHANCE_MORE)

class FotoNegativa:
    def aplicar(self, imagem):
        return ImageOps.invert(imagem.convert("RGB"))

class Contorno:
    def aplicar(self, imagem):
        return imagem.convert("RGB").filter(ImageFilter.CONTOUR)
    
class Blurred:
    def aplicar(self, imagem):
        return imagem.convert("RGB").filter(ImageFilter.GaussianBlur(radius=5))