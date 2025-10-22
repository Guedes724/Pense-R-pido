import customtkinter as ctk

# Inicialização do tema
ctk.set_appearance_mode("System")  # opções: "System" (padrão), "Dark", "Light"
ctk.set_default_color_theme("blue")  # opções: "blue", "green", "dark-blue"

# Criando a janela principal
class App(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("App Base com CustomTkinter")
        self.geometry("400x300")

        # Label
        self.label = ctk.CTkLabel(self, text="Digite algo:")
        self.label.pack(pady=10)

        # Campo de entrada
        self.entry = ctk.CTkEntry(self, placeholder_text="Seu texto aqui...")
        self.entry.pack(pady=10)

        # Botão
        self.button = ctk.CTkButton(self, text="Clique aqui", command=self.on_click)
        self.button.pack(pady=10)

        # Resultado
        self.result_label = ctk.CTkLabel(self, text="")
        self.result_label.pack(pady=10)

    def on_click(self):
        texto = self.entry.get()
        self.result_label.configure(text=f"Você digitou: {texto}")

# Rodando o app
if __name__ == "__main__":
    app = App()
    app.mainloop()
