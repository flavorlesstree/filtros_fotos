import os, threading
import tkinter as tk
from tkinter import filedialog, simpledialog
from tkinter import ttk, messagebox
import requests
from PIL import Image, ImageTk


root = tk.Tk()
root.title("Filtros em imagem")
root.geometry("700x500")

tela_inicial = tk.Frame(root)
tela_inicial.pack(fill="both", expand=True)

#apenas para q os botões fiquem redimensionavéis.
container_menu = tk.Frame(tela_inicial)
container_menu.pack(expand=True, fill="x", padx=150)

def escolher():
    caminho = filedialog.askopenfilename(
        title="Escolha uma imagem",
        filetypes=[("Imagens", "*.png *.jpg *.jpeg"), ("Todos", "*.*")],
    )
    #if caminho:                           # string vazia se o usuário cancelar
       # rotulo.config(text=caminho)

#os frames
'''
tela_carregamento = tk.Frame(root)
tela_filtros = tk.Frame(root)
tela_resultado = tk.Frame(root)



def mostrar_tela(tela_destino):
    # Esconde todas as telas primeiro
    for tela in (root, tela_carregamento, tela_filtros, tela_resultado):
        tela.pack_forget()
    
    # Mostra apenas a tela desejada
    tela_destino.pack(fill="both", expand=True)
'''
def botao_funciona():
    print ("selecionado opcao yay")
    
class AppFiltros:
    def __init__(self, root):
        self.root = root
        self.root.title("Filtros em imagem")
        self.root.geometry("700x520")

        self.imagem_original = None
        self.imagem_atual = None
        self.imagem_tk = None

        # Criação dos 3 Frames principais
        self.tela_inicial = tk.Frame(root)
        self.tela_carregamento = tk.Frame(root)
        self.tela_filtros = tk.Frame(root)

        self.montar_tela_inicial()
        self.montar_tela_carregamento()
        self.montar_tela_filtros()

        self.mostrar_tela(self.tela_inicial)

    def mostrar_tela(self, tela_destino, msg_erro=""):
        for tela in (self.tela_inicial, self.tela_carregamento, self.tela_filtros):
            tela.pack_forget()
        
        # Atualiza o aviso de erro na tela inicial caso tenha ocorrido falha
        if tela_destino == self.tela_inicial:
            self.label_erro.config(text=msg_erro)

        tela_destino.pack(fill="both", expand=True)

    # --- TELA 1: INICIAL (Com espaço reservado para erro) ---
    def montar_tela_inicial(self):
        container = tk.Frame(self.tela_inicial)
        container.pack(expand=True, fill="x", padx=160)

        # Mensagem de erro invisível até algo dar errado
        self.label_erro = tk.Label(container, text="", fg="red", font=("Arial", 10, "bold"), wraplength=350)
        self.label_erro.pack(pady=(0, 15))

        tk.Button(container, text="Selecionar imagem", height=2, command=self.acao_selecionar_pc).pack(fill="x", pady=5)
        tk.Label(container, text="Formatos aceitos: .png e .jpg", fg="gray", font=("Arial", 8)).pack(pady=(0, 10))

        tk.Button(container, text="Inserir link", height=2, command=self.acao_inserir_link).pack(fill="x", pady=5)
        tk.Button(container, text="Fechar programa", height=2, command=self.root.destroy).pack(fill="x", pady=5)
#mostrar_tela(tela_inicial)
root.mainloop()

