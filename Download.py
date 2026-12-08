from pathlib import Path
from urllib.parse import unquote, urlparse
import mimetypes
import re
import requests


class Download:
    EXTENSOES_PERMITIDAS = {".jpg", ".png"}

    def __init__(self, pasta="Imagens", timeout=30):
        self.pasta = Path(pasta)
        self.timeout = timeout

    def validar_url(self, url):
        if not isinstance(url, str) or not url.strip():
            raise ValueError("A URL não pode ser vazia.")
        
        parsed = urlparse(url.strip())

        if parsed.scheme not in {"http", "https"} or not parsed.netloc:
            raise ValueError(f"URL inválida: {url}")

    def sanitizar_nome(self, nome):
        limpo = re.sub(r'[\\/:*?"<>|]+', "_", nome).strip(" .")
        if not limpo:
            raise ValueError("Não foi possível determinar um nome de arquivo válido.")
        return limpo

    def resolver_extensao(self, content_type):
        mime = content_type.split(";")[0].strip().lower()
        if not mime.startswith("image/"):
            raise ValueError(f"Conteúdo inesperado (Content-Type): {content_type!r}")

        extensao = mimetypes.guess_extension(mime, strict=True)
        if extensao == ".jpe":
            extensao = ".jpg"

        if extensao not in self.EXTENSOES_PERMITIDAS:
            raise ValueError(f"Tipo de imagem não permitido ({extensao}): use apenas .jpg ou .png.")

        return extensao

    def resolver_nome(self, url, nome):
        if nome is not None:
            return self.sanitizar_nome(str(nome))

        bruto = Path(unquote(urlparse(url).path)).stem
        return self.sanitizar_nome(bruto)

    def baixar(self, URL, nome=None, pasta_path=None, sobrescrever=True):
        self.validar_url(URL)
        nome_arquivo = self.resolver_nome(URL, nome)

        pasta = self.pasta if pasta_path is None else Path(pasta_path)
        pasta.mkdir(parents=True, exist_ok=True)

        res = requests.get(URL, headers={"User-Agent": "Mozilla/5.0"}, timeout=self.timeout)
        res.raise_for_status()

        if not res.content:
            raise ValueError("Resposta vazia ao baixar a imagem.")

        extensao = self.resolver_extensao(res.headers.get("Content-Type", ""))
        destino = pasta / f"{nome_arquivo}{extensao}"

        if not sobrescrever and destino.exists():
            raise FileExistsError(f"O arquivo já existe: {destino}")

        with open(destino, "wb") as f:
            f.write(res.content)

        return destino