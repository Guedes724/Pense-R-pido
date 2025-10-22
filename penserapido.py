import customtkinter as ctk
import mysql.connector
import random
from PIL import Image

def conectar():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="root",
        database="pense_rapido"
    )

def clear_screen(app):
    for widget in app.winfo_children():
        widget.destroy()

def criar_menu(app):
    menu_frame = ctk.CTkFrame(app)
    menu_frame.pack(fill="both", expand=True)
    img = ctk.CTkImage(light_image=Image.open("penserapidomelho.png"), size=(400, 200))    
    ctk.CTkLabel(menu_frame, text="", image=img).pack(pady=0)

    btn_cadastro = ctk.CTkButton(menu_frame, text="Cadastrar Perguntas", command=lambda: tela_categorias(app), width=200, height=40)
    btn_cadastro.pack(pady=20)

    # Aqui foi alterado para chamar a seleção de categoria para o quiz
    btn_play = ctk.CTkButton(menu_frame, text="Iniciar Quiz", command=lambda: escolher_categoria_quiz(app), width=200, height=40)
    btn_play.pack(pady=10)

def tela_quiz_placeholder(app):
    clear_screen(app)
    frame = ctk.CTkFrame(app)
    frame.pack(fill="both", expand=True)
    label = ctk.CTkLabel(frame, text="Quiz em desenvolvimento! Volte ao menu para cadastrar perguntas.", font=("Arial", 16))
    label.pack(pady=50)
    btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(app))
    btn_voltar.pack(pady=20)

def tela_categorias(app):
    clear_screen(app)
    frame = ctk.CTkFrame(app)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Escolha a Categoria para Cadastro", font=("Arial", 20, "bold"))
    titulo.pack(pady=30)

    categorias = ["Banco de Dados", "Português", "História", "Geografia", "Programação", "Manutenção de Software", "LGPD"]

    for cat in categorias:
        btn_cat = ctk.CTkButton(frame, text=cat, command=lambda c=cat: tela_cadastro_pergunta(app, c), width=250, height=40)
        btn_cat.pack(pady=10)

    btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(app))
    btn_voltar.pack(pady=20)

def tela_cadastro_pergunta(app, categoria):
    clear_screen(app)
    frame = ctk.CTkFrame(app)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text=f"Cadastrar Pergunta - Categoria: {categoria}", font=("Arial", 20, "bold"))
    titulo.pack(pady=10)

    lbl_pergunta = ctk.CTkLabel(frame, text="Pergunta:", font=("Arial", 14, "bold"))
    lbl_pergunta.pack(pady=5)
    pergunta_entry = ctk.CTkEntry(frame, placeholder_text="Digite a pergunta", height=40, width=550)
    pergunta_entry.pack(pady=5)

    lbl_resposta = ctk.CTkLabel(frame, text="Resposta Correta:", font=("Arial", 14, "bold"))
    lbl_resposta.pack(pady=(20, 3))
    resposta_entry = ctk.CTkEntry(frame, placeholder_text="Digite a resposta correta (texto livre)", height=40, width=550)
    resposta_entry.pack(pady=5)

    def salvar():
        pergunta = pergunta_entry.get().strip()
        resposta = resposta_entry.get().strip()

        if not pergunta or not resposta:
            aviso = ctk.CTkLabel(frame, text="Preencha a pergunta e a resposta corretamente!", text_color="red", font=("Arial", 12))
            aviso.pack(pady=10)
            return

        try:
            conn = conectar()
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO perguntas (pergunta, categoria, resposta) VALUES (%s, %s, %s)",
                (pergunta , categoria, resposta)
            )
            conn.commit()
            conn.close()

            sucesso = ctk.CTkLabel(frame, text="Pergunta cadastrada com sucesso!", text_color="green", font=("Arial", 14, "bold"))
            sucesso.pack(pady=20)

            pergunta_entry.delete(0, "end")
            resposta_entry.delete(0, "end")

        except mysql.connector.Error as err:
            erro = ctk.CTkLabel(frame, text=f"Erro no banco: {str(err)}", text_color="red", font=("Arial", 12))
            erro.pack(pady=10)

    btn_salvar = ctk.CTkButton(frame, text="Cadastrar", command=salvar, width=150, height=40)
    btn_salvar.pack(pady=20)

    def continuar():
        for widget in frame.winfo_children():
            if isinstance(widget, ctk.CTkLabel) and ("sucesso" in str(widget.cget("text")) or "Erro" in str(widget.cget("text")) or "Preencha" in str(widget.cget("text"))):
                widget.destroy()
        pergunta_entry.delete(0, "end")
        resposta_entry.delete(0, "end")

    btn_continuar = ctk.CTkButton(frame, text="Continuar Cadastrando", command=continuar, width=200, height=40)
    btn_continuar.pack(pady=5)
    
    btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(app), width=150, height=40)
    btn_voltar.pack(pady=10)

def voltar_menu(app):
    clear_screen(app)
    criar_menu(app)

# --- FUNÇÕES NOVAS PARA QUIZ ---

def escolher_categoria_quiz(app):
    clear_screen(app)
    frame = ctk.CTkFrame(app)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text="Escolha a Categoria do Quiz", font=("Arial", 20, "bold"))
    titulo.pack(pady=30)

    categorias = ["Banco de Dados", "Português", "História", "Geografia", "Programação", "Manutenção de Software", "LGPD"]

    for cat in categorias:
        btn = ctk.CTkButton(frame, text=cat, command=lambda c=cat: iniciar_quiz(app, c), width=250, height=40)
        btn.pack(pady=10)

    btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(app))
    btn_voltar.pack(pady=20)


def iniciar_quiz(app, categoria):
    clear_screen(app)
    frame = ctk.CTkFrame(app)
    frame.pack(fill="both", expand=True)

    titulo = ctk.CTkLabel(frame, text=f"Quiz - Categoria: {categoria}", font=("Arial", 20, "bold"))
    titulo.pack(pady=20)

    pergunta_label = ctk.CTkLabel(frame, text="", font=("Arial", 16))
    pergunta_label.pack(pady=20)

    resposta_label = ctk.CTkLabel(frame, text="", font=("Arial", 14), text_color="green")
    resposta_label.pack(pady=10)

    btn_mostrar = ctk.CTkButton(frame, text="Mostrar Resposta")
    btn_mostrar.pack(pady=10)

    btn_proxima = ctk.CTkButton(frame, text="Próxima Pergunta")
    btn_proxima.pack(pady=10)

    btn_voltar = ctk.CTkButton(frame, text="Voltar ao Menu", command=lambda: voltar_menu(app))
    btn_voltar.pack(pady=20)

    conn = conectar()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT pergunta, resposta FROM perguntas WHERE categoria = %s", (categoria,))
    perguntas = cursor.fetchall()
    conn.close()

    random.shuffle(perguntas)
    index = [0]

    if not perguntas:
        pergunta_label.configure(text="Nenhuma pergunta cadastrada para essa categoria.")
        btn_mostrar.configure(state="disabled")
        btn_proxima.configure(state="disabled")
        return

    def mostrar_pergunta():
        pergunta_label.configure(text=perguntas[index[0]]['pergunta'])
        resposta_label.configure(text="")
        btn_mostrar.configure(state="normal")
        btn_proxima.configure(state="disabled")

    def mostrar_resposta():
        resposta_label.configure(text=perguntas[index[0]]['resposta'])
        btn_mostrar.configure(state="disabled")
        btn_proxima.configure(state="normal")

    def proxima_pergunta():
        index[0] += 1
        if index[0] < len(perguntas):
            mostrar_pergunta()
        else:
            pergunta_label.configure(text="Fim do quiz! 😃")
            resposta_label.configure(text="")
            btn_mostrar.configure(state="disabled")
            btn_proxima.configure(state="disabled")

    btn_mostrar.configure(command=mostrar_resposta)
    btn_proxima.configure(command=proxima_pergunta)

    mostrar_pergunta()

# --- FIM DAS FUNÇÕES ---

if __name__ == "__main__":
    ctk.set_appearance_mode("system")
    ctk.set_default_color_theme("green")
    app = ctk.CTk()
    app.title("PenseRápido - Quiz Educacional")
    app.geometry("800x450")

    criar_menu(app)
    app.mainloop()
