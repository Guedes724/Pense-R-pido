import customtkinter as ctk
# Configura o tema (opcional)
ctk.set_appearance_mode("dark")  # "dark" ou "light"
ctk.set_default_color_theme("blue")  # temas: "blue", "dark-blue", "green"
# Cria a janela principal
root = ctk.CTk()
root.geometry("400x300")
root.title("Exemplo CustomTkinter")
# Cria um botão customizado
botao = ctk.CTkButton(root, text="Clique aqui")
botao.pack(pady=20)
root.iconbitmap("CatholicTemple_icon-icons.com_74916 (1).ico")
# Executa a aplicação
root.mainloop()
