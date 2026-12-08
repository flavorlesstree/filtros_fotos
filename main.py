from pathlib import Path
import re
import sys

import requests

from Download import Download
from Imagem import Imagem
from filtros import (
    Blurred,
    Cartoon,
    Contorno,
    EscalaCinza,
    FotoNegativa,
    PretoBranco,
)

class NaoDeveSerVazioError(Exception):
    def __init__(self, mensagem):
        super().__init__(mensagem)

class App:
    EXTENSOES_VALIDAS = {".jpg", ".png"}

    def __init__(self):
        self.imagem_atual = None
        self.caminho_atual = None
        #salva diretamente no diretório corrente
        self.downloader = Download("Imagens/")

    def _montar_filtros(self):
        return {
            "1": ("Escala de Cinza", EscalaCinza()),
            "2": ("Preto e Branco", PretoBranco()),
            "3": ("Filtro Cartoon", Cartoon()),
            "4": ("Modo Foto Negativa", FotoNegativa()),
            "5": ("Modo Contorno", Contorno()),
            "6": ("Modo Blurred", Blurred()),
        }

    def informar_caminho_imagem(self):
        entrada = input("Insira o caminho local ou URL da imagem (.jpg ou .png): ").strip()
        if not entrada:
            raise NaoDeveSerVazioError("Erro: O caminho ou URL não pode estar vazio.")

        if entrada.startswith(("http://", "https://")):
            print("Baixando imagem da URL...")
            caminho_salvo = self.downloader.baixar(entrada)
            caminho_obj = Path(caminho_salvo)
            print(f"Download concluído em: {caminho_obj}")
        else:
            caminho_obj = Path(entrada)

        imagem_pil = Imagem(str(caminho_obj)).carregar()
        self.caminho_atual = caminho_obj
        self.imagem_atual = imagem_pil
        print(f"Imagem carregada com sucesso: '{caminho_obj.name}'")

    def escolher_e_aplicar_filtro(self):
        if self.imagem_atual is None or self.caminho_atual is None:
            print("Erro: Nenhuma imagem carregada! Use a opção 1 primeiro.")
            return

        opcoes = self._montar_filtros()

        print("\n--- Escolha o filtro ---")
        for chave, (nome, _) in opcoes.items():
            print(f"{chave}. {nome}")

        escolha = input("Digite o número do filtro: ").strip()
        if escolha not in opcoes:
            print("Opção de filtro inválida.")
            return

        nome_filtro, filtro_obj = opcoes[escolha]

        try:
            # Recarrega a imagem original do disco para que o filtro não se acumule
            imagem_original = Imagem(str(self.caminho_atual)).carregar()
            imagem_filtrada = filtro_obj.aplicar(imagem_original)

            base_nome = re.sub(r"[^a-zA-Z0-9_-]", "_", self.caminho_atual.stem)
            slug_filtro = re.sub(r"[^a-zA-Z0-9_-]", "_", nome_filtro.lower())
            extensao = (
                self.caminho_atual.suffix.lower()
                if self.caminho_atual.suffix.lower() in self.EXTENSOES_VALIDAS
                else ".png"
            )

            destino = Path.cwd() / f"{base_nome}_{slug_filtro}{extensao}"
            contador = 1
            while destino.exists():
                destino = Path.cwd() / f"{base_nome}_{slug_filtro}_{contador}{extensao}"
                contador += 1

            imagem_filtrada.save(destino)
            print(f"Filtro '{nome_filtro}' aplicado e salvo em '{destino.name}'!")
        except (FileNotFoundError, ValueError, OSError, AttributeError) as e:
            print(f"Erro ao aplicar ou salvar o filtro: {e}")

    def listar_imagens_diretorio(self):
        try:
            diretorio = Path.cwd()
            arquivos = sorted(
                (
                    item
                    for item in diretorio.iterdir()
                    if item.is_file() and item.suffix.lower() in self.EXTENSOES_VALIDAS
                ),
                key=lambda p: p.name.lower(),
            )

            print(f"\n--- Imagens (.jpg / .png) no diretório corrente ({diretorio}) ---")
            if not arquivos:
                print("Nenhuma imagem .jpg ou .png encontrada no diretório atual.")
                return

            for indice, arquivo in enumerate(arquivos, start=1):
                tamanho_kb = arquivo.stat().st_size / 1024
                print(f"{indice}. {arquivo.name} ({tamanho_kb:.1f} KB)")
        except OSError as e:
            print(f"Erro ao listar o diretório corrente: {e}")

    def mostrar_opcoes(self):
        print("\n" + "=" * 35)
        print("MENU PRINCIPAL")
        print("=" * 35)
        if self.caminho_atual is not None:
            print(f"Imagem atual: {self.caminho_atual.name}")
        print("1 - Informar o caminho da imagem")
        print("2 - Escolher o filtro a ser aplicado")
        print("3 - LISTAR arquivos de imagens do diretório corrente")
        print("4 - SAIR")

    def ler_opcao_menu(self):
        while True:
            try:
                entrada = input("\nQual das opções? ").strip()
                if not entrada:
                    raise NaoDeveSerVazioError("Erro: Insira algo como opção. Tente novamente.")
                return int(entrada)
            except NaoDeveSerVazioError as e:
                print(e)
            except ValueError:
                print("Erro: Somente deve ser um número! Tente novamente.")

    def main(self):
        while True:
            try:
                self.mostrar_opcoes()
                menu = self.ler_opcao_menu()

                match menu:
                    case 1:
                        self.informar_caminho_imagem()
                    case 2:
                        self.escolher_e_aplicar_filtro()
                    case 3:
                        self.listar_imagens_diretorio()
                    case 4:
                        print("Encerrando o programa...")
                        sys.exit(0)
                    case _:
                        print("Opção inexistente! Escolha entre 1 e 4.")

            except (
                NaoDeveSerVazioError,
                ValueError,
                FileNotFoundError,
                requests.RequestException,
                OSError,
            ) as e:
                print(e)

            except (KeyboardInterrupt, EOFError):
                print("\nPrograma encerrado.")
                sys.exit(0)

            except Exception as e:
                print(f"Erro inesperado: {e}")
                print("\nPrograma encerrado.")
                sys.exit(0)


if __name__ == "__main__":
    app = App()
    app.main()
        
