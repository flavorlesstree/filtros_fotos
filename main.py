import os
import sys
from filtros import (
    EscalaCinza,
    PretoBranco,
    Cartoon,
    FotoNegativa,
    Contorno,
    Blurred,
)
from Download import Download

class NaoDeveSerVazioError(Exception):
    pass
class App:
    def __init__(self):
        self.imagem_atual = None
        self.caminho_atual = None
        self.downloader = Download("Imagens")

    def escolher_e_aplicar_filtro(self):
        if self.imagem_atual is None:
            print("Erro: Nenhuma imagem carregada! Use a opção 1 primeiro.")
            return
        opcoes = {
            "1": ("Escala de Cinza", EscalaCinza()),
            "2": ("Preto e Branco", PretoBranco()),
            "3": ("Cartoon", Cartoon()),
            "4": ("Foto Negativa", FotoNegativa()),
            "5": ("Contorno", Contorno()),
            "6": ("Blurred", Blurred()),
        }

        print("\n--- Escolha o filtro ---")
        for chave, (nome, _) in opcoes.items():
            print(f"{chave}. {nome}")

        escolha = input("Digite o número do filtro: ").strip()

        if escolha not in opcoes:
            print("Opção de filtro inválida.")
            return

        nome_filtro, filtro_obj = opcoes[escolha]
        imagem_filtrada = filtro_obj.aplicar(self.imagem_atual)

        nome_saida = f"resultado_{nome_filtro.lower().replace(' ', '_')}.png"
        imagem_filtrada.save(nome_saida)
        print(f"Filtro '{nome_filtro}' aplicado e salvo como '{nome_saida}'!")

    def listar_imagens_diretorio(self):
        pass
    def mostrar_opcoes(self):
        print("\n" + "=" * 30)
        print("OPÇÕES")
        print("=" * 30)
        print("1 - Informar o caminho da imagem (local ou URL)")
        print("2 - Escolher o filtro a ser aplicado")
        print("3 - Listar arquivos de imagens do diretório corrente")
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
                        caminho = input("Insira o caminho local ou URL da imagem: ").strip()
                        if caminho.startswith(("http://", "https://")):
                            onde_salvou = self.downloader.baixar(caminho)
                            #chama classe Imagem aqui
                            # self.imagem_atual = Imagem(onde_salvou).carregar()
                        else:
                            pass
                            #chama classe Imagem aqui
                            # self.imagem_atual = Imagem(caminho).carregar()
                    case 2:
                        self.escolher_e_aplicar_filtro()
                    case 3:
                        self.listar_imagens_diretorio()
                    case 4:
                        print("Encerrando o programa...")
                        sys.exit()
                    case _:
                        print("Opção inexistente! Escolha entre 1 e 4.")

            except ValueError as e:
                print(e)
                
if __name__ == "__main__":
    app = App()
    app.main()