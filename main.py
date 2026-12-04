import os, threading
import tkinter as tk
from tkinter import filedialog, simpledialog
from tkinter import ttk, messagebox
import requests
from PIL import Image, ImageTk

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


    def escolher_imagem(self):
        caminho = filedialog.askopenfilename(
            title="Escolha uma imagem",
            filetypes=[("Imagens", "*.png *.jpg *.jpeg"), ("Todos os arquivos", "*.*")]
        )
        # se cancelou ou não selecionou nada
        if not caminho:
            self.mostrar_tela(self.tela_inicial, "Nada foi selecionado. Tente novamente")
            return
        try:
            img = Image.open(caminho)
            img.verify() # valida se o arquivo não está corrompido
            img = Image.open(caminho) # reabre após o verify()
            self.abrir_editor(img)
        except Exception:
            self.mostrar_tela(self.tela_inicial, "O arquivo selecionado possui problema(s).")

    def mostrar_tela(self, tela_destino, msg_erro=""):
        for tela in (self.tela_inicial, self.tela_carregamento, self.tela_filtros):
            tela.pack_forget()
        
        # Atualiza o aviso de erro na tela inicial caso tenha ocorrido falha
        if tela_destino == self.tela_inicial:
            self.label_erro.config(text=msg_erro)

        tela_destino.pack(fill="both", expand=True)

    # tela 1 ---
    def montar_tela_inicial(self):
        container = tk.Frame(self.tela_inicial)
        container.pack(expand=True, fill="x", padx=160)

        # mensagem de erro invisível até algo dar errado
        self.label_erro = tk.Label(container, text="", fg="red", font=("Arial", 10, "bold"), wraplength=350)
        self.label_erro.pack(pady=(0, 15))

        tk.Button(container, text="Selecionar imagem", height=2, command=self.escolher_imagem).pack(fill="x", pady=5)
        tk.Label(container, text="Formatos aceitos: .png e .jpg", fg="gray", font=("Arial", 8)).pack(pady=(0, 10))

        tk.Button(container, text="Inserir link", height=2, command=self.acao_inserir_link).pack(fill="x", pady=5)
        tk.Button(container, text="Fechar programa", height=2, command=self.root.destroy).pack(fill="x", pady=5)

    #
    def montar_tela_carregamento(self):
        container = tk.Frame(self.tela_carregamento)
        container.pack(expand=True, fill="x", padx=120)

        self.label_progresso = tk.Label(container, text="0% concluído...", font=("Arial", 11))
        self.label_progresso.pack(pady=(0, 10))

        self.barra = ttk.Progressbar(container, mode="determinate", maximum=100)
        self.barra.pack(fill="x", ipady=8)

    def montar_tela_filtros(self):
        pass

    def acao_inserir_link(self):
        url = simpledialog.askstring("Inserir link", "Cole o link da imagem:")
        # Se clicou em Cancelar ou deixou vazio, volta com erro
        if not url:
            self.mostrar_tela(self.tela_inicial, "Nenhum link foi inserido.")
            return
        #TODO:tratar erros.
        self.mostrar_tela(self.tela_carregamento)

    def abrir_editor(self, img):
        print("Imagem carregada com sucesso! Tamanho:", img.size)


# --- INICIALIZAÇÃO DO PROGRAMA ---
root = tk.Tk()
app = AppFiltros(root) 
root.mainloop()