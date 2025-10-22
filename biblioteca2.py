import tkinter as tk
from tkinter import messagebox, Toplevel
import mysql.connector

bd = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="biblioteca"
)

cursor = bd.cursor()

def cadastro_usuario(nome, email, janela):
    if nome and email:
        cursor.execute("INSERT INTO usuarios (nome, email) VALUES (%s, %s)", (nome, email))
        bd.commit()
        messagebox.showinfo("Sucesso", "Usuário Cadastrado!", parent=janela)
    else:
        messagebox.showwarning("Erro", "Preencha todos os campos.", parent=janela)

def cadastrar_livro(titulo, autor, disponivel, janela):
    if titulo and autor:
        cursor.execute(
            "INSERT INTO livros (titulo, autor, disponivel) VALUES (%s, %s, %s)",
            (titulo, autor, disponivel)
        )
        bd.commit()
        messagebox.showinfo("Sucesso", "Livro cadastrado!", parent=janela)
    else:
        messagebox.showwarning("Erro", "Preencha todos os campos.", parent=janela)

def mostrar_livros_disponiveis():
    janela = Toplevel()
    janela.title("Livros Disponíveis")
    janela.geometry("400x300")
    
    cursor.execute("SELECT titulo, autor FROM livros WHERE disponivel = TRUE")
    livros = cursor.fetchall()
    
    if livros:
        for livro in livros:
            tk.Label(janela, text=f"Título: {livro[0]} | Autor: {livro[1]}").pack()
    else:
        tk.Label(janela, text="Não há livros disponíveis.").pack()

def tela_emprestimo():
    janela = Toplevel()
    janela.title("Empréstimo de Livros")
    janela.geometry("400x250")

    tk.Label(janela, text="ID do Usuário").pack()
    entrada_usuario = tk.Entry(janela)
    entrada_usuario.pack()

    tk.Label(janela, text="ID do Livro").pack()
    entrada_livro = tk.Entry(janela)
    entrada_livro.pack()

    tk.Button(
        janela, text="Registrar Empréstimo", 
        command=lambda: registrar_emprestimo(entrada_usuario.get(), entrada_livro.get(), janela)
    ).pack(pady=10)

def registrar_emprestimo(id_usuario, id_livro, janela):
    cursor.execute(
        "INSERT INTO emprestimos (id_livro, id_usuario, data_emprestimo) VALUES (%s, %s, CURDATE())",
        (id_livro, id_usuario)
    )
    cursor.execute("UPDATE livros SET disponivel = FALSE WHERE id = %s", (id_livro,))
    bd.commit()
    messagebox.showinfo("Sucesso", "Empréstimo registrado!", parent=janela)

def tela_devolucao():
    janela = Toplevel()
    janela.title("Devolução de Livros")
    janela.geometry("400x250")

    tk.Label(janela, text="ID do Usuário").pack()
    entrada_usuario = tk.Entry(janela)
    entrada_usuario.pack()

    tk.Label(janela, text="ID do Livro").pack()
    entrada_livro = tk.Entry(janela)
    entrada_livro.pack()

    tk.Button(
        janela, text="Registrar Devolução",
        command=lambda: registrar_devolucao(entrada_usuario.get(), entrada_livro.get(), janela)
    ).pack(pady=10)

def registrar_devolucao(id_usuario, id_livro, janela):
    cursor.execute(
        "UPDATE emprestimos SET devolvido = TRUE, data_devolucao = CURDATE() WHERE id_livro = %s AND id_usuario = %s",
        (id_livro, id_usuario)
    )
    cursor.execute("UPDATE livros SET disponivel = TRUE WHERE id = %s", (id_livro,))
    bd.commit()
    messagebox.showinfo("Sucesso", "Devolução registrada!", parent=janela)

def tela_cadastro_livros():
    janela = Toplevel()
    janela.title("Cadastro de Livros")
    janela.geometry("400x250")

    tk.Label(janela, text="Título").pack()
    entrada_titulo = tk.Entry(janela)
    entrada_titulo.pack()

    tk.Label(janela, text="Autor").pack()
    entrada_autor = tk.Entry(janela)
    entrada_autor.pack()

    tk.Label(janela, text="Disponível (1=Sim, 0=Não)").pack()
    entrada_disp = tk.Entry(janela)
    entrada_disp.insert(0, "1")
    entrada_disp.pack()

    tk.Button(
        janela, text="Cadastrar Livro",
        command=lambda: cadastrar_livro(
            entrada_titulo.get(), entrada_autor.get(),
            int(entrada_disp.get()), janela
        )
    ).pack(pady=10)

def tela_cadastro():
    janela = Toplevel()
    janela.title("Cadastro de Usuários")
    janela.geometry("600x500")

    tk.Label(janela, text="Nome").pack()
    entrada_nome = tk.Entry(janela)
    entrada_nome.pack()

    tk.Label(janela, text="Email").pack()
    entrada_email = tk.Entry(janela)
    entrada_email.pack()

    tk.Button(janela, text="Cadastrar Usuário", command=lambda:cadastro_usuario(entrada_nome.get(),entrada_email.get(),janela)).pack(pady=10)

janela = tk.Tk()
janela.geometry("600x500")
janela.title("Gerenciamento de Empréstimos")

tk.Label(janela, text="Bem Vindo à Biblioteca", font=("Arial", 14, "bold"), fg="blue").pack(pady=20)

tk.Button(janela, text="Cadastrar Usuário", width=25, command=tela_cadastro).pack(pady=10)
tk.Button(janela, text="Cadastrar Livro", width=25, command=tela_cadastro_livros).pack(pady=10)
tk.Button(janela, text="Livros Disponíveis", width=25, command=mostrar_livros_disponiveis).pack(pady=10)
tk.Button(janela, text="Registrar Empréstimo", width=25, command=tela_emprestimo).pack(pady=10)
tk.Button(janela, text="Registrar Devolução", width=25, command=tela_devolucao).pack(pady=10)

janela.mainloop()