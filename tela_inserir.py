import customtkinter as ctk

class TelaInserir(ctk.CTkToplevel):
    """
    Esta classe representa a janela "pop-up" para inserir um novo chamado.
    Ela herda de CTkToplevel (uma janela secundária).
    """

    def __init__(self, master, arvore, callback_atualizar):
        """
        Inicializador da janela.
        """
        super().__init__(master)
        self.title("Inserir Novo Chamado")
        
        # --- CORREÇÃO AQUI ---
        # Aumentamos a altura de 250 para 320
        self.geometry("300x320") 
        # --- FIM DA CORREÇÃO ---

        self.transient(master)  # Mantém esta janela à frente da principal
        self.grab_set()         # Impede interação com a janela principal

        self.arvore = arvore
        self.callback_atualizar = callback_atualizar

        # --- Widgets ---

        self.label_nome = ctk.CTkLabel(self, text="Nome:")
        # Aumentei o pady(top) para 20 para um espaçamento melhor
        self.label_nome.pack(pady=(20, 0)) 

        self.entry_nome = ctk.CTkEntry(self, placeholder_text="Ex: Ricardo")
        self.entry_nome.pack(pady=5, padx=20, fill="x")

        self.label_desc = ctk.CTkLabel(self, text="Descrição:")
        self.label_desc.pack(pady=(10, 0))

        self.entry_desc = ctk.CTkEntry(self, placeholder_text="Ex: Erro no sistema")
        self.entry_desc.pack(pady=5, padx=20, fill="x")

        self.label_prioridade = ctk.CTkLabel(self, text="Prioridade:")
        self.label_prioridade.pack(pady=(10, 0))

        # Usamos um OptionMenu para limitar a prioridade a 1, 2, ou 3
        self.option_prioridade = ctk.CTkOptionMenu(self, values=["1", "2", "3"])
        self.option_prioridade.set("2") # Valor padrão
        self.option_prioridade.pack(pady=5)

        self.btn_salvar = ctk.CTkButton(self, text="Salvar", command=self.salvar_chamado)
        # Aumentei o pady(top) para 20
        self.btn_salvar.pack(pady=(20, 10))

    def salvar_chamado(self):
        """
        Pega os dados dos campos de entrada, insere na árvore
        e fecha a janela.
        """
        # 1. Obter os dados da interface
        nome = self.entry_nome.get()
        desc = self.entry_desc.get()
        try:
            prioridade = int(self.option_prioridade.get())
        except ValueError:
            prioridade = 2 
            
        # 2. Validar se os campos não estão vazios
        if not nome or not desc:
            print("Erro: Nome e Descrição não podem estar vazios.")
            # (Aqui poderíamos exibir uma mensagem de erro para o usuário)
            return

        # 3. Inserir na árvore
        self.arvore._inserir(prioridade, desc, nome)
        
        print(f"Novo chamado inserido: {nome}, Prioridade {prioridade}")

        # 4. Chamar a função de "callback"
        self.callback_atualizar()

        # 5. Fechar esta janela "pop-up"
        self.destroy()