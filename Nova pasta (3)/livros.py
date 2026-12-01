import datetime
import tkinter as tk
from tkinter import messagebox

aba = tk.Tk()
erro = messagebox.showerror
def salvar():
    cabecalho = "Código,Livro,Autor,Sinopse,Data"
    livro = nomelivro.get()
    livro = livro.strip()
    autor = nomeautor.get()
    autor = autor.strip()
    sinopse = textosinopse.get()
    sinopse = sinopse.strip()
    data = datetime.datetime.now().strftime("%d/%m/%Y")

    if livro == "":
        erro("ERRO","O campo nome do livro não deve ser vazio!")

        return
    if autor == "":
        erro("ERRO","O campo autor não deve ser vazio!")
        return
    if sinopse == "":
        erro("ERRO","O campo sinopse não deve ser vazio!")
        return
    try:
        ler = open("livros.csv", "r", encoding="utf-8")
        codigo = len(ler.readlines())
        ler.close()
    except FileNotFoundError:
        codigo = 1
        escrevercabecalho = open("livros.csv", "a", encoding="utf-8")
        escrevercabecalho.write(f"{cabecalho}\n")
        escrevercabecalho.close()
    arquivo = open("livros.csv", "a", encoding="utf-8")
    arquivo.write(f"{codigo},{livro},{autor},{sinopse},{data}\n")
    arquivo.close()
def mostrar_livros():
    try:
        ler = open("livros.csv", "r", encoding="utf-8")
    except FileNotFoundError:
        erro("ERRO","Nenhum livro cadastrado ainda!")
        return
    linhas = ler.readlines()
    ler.close()
    texto =""
    for linha in linhas[1:]:
        campos = linha.strip().split(",")
        texto += f"{campos[1]} | {campos[2]} | {campos[3]} | {campos[4]}\n"
    nova_janela = tk.Toplevel(aba)
    nova_janela.title("Histórico")
    tk.Label(nova_janela, text="Livro | Autor | Sinopse | Data", font=("Arial", 10, "bold")).pack()
    tk.Label(nova_janela, text=texto).pack()
perguntanome = tk.Label(aba, text=("Qual o nome do livro?"))
perguntanome.pack()
nomelivro = tk.Entry(aba)
nomelivro.pack()
perguntaautor = tk.Label(aba, text=("Qual o nome do autor?"))
perguntaautor.pack()
nomeautor = tk.Entry(aba)
nomeautor.pack()
perguntasinopse = tk.Label(aba, text=("Qual é a sinopse?"))
perguntasinopse.pack()
textosinopse = tk.Entry(aba)
textosinopse.pack()
tk.Button(aba, text="Salvar", command=salvar).pack()
tk.Button(aba, text="Histórico", command=mostrar_livros).pack()
aba.mainloop()