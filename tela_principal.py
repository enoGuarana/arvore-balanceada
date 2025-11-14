import customtkinter as ctk
from ArvoreBinaria import ArvoreBinaria 
from tela_inserir import TelaInserir   
from tela_arvore import TelaArvore      
# A 'tela_prioridade' não é mais necessária
# from tela_prioridade import TelaPrioridade 

ctk.set_appearance_mode("System") 
ctk.set_default_color_theme("blue")

class App(ctk.CTk):
    
    def __init__(self):
        super().__init__()

        self.title("Busca de Chamados")
        self.geometry("800x600")

        self.arvore = ArvoreBinaria(8192)
        self.node_selecionado = None 
        
        # --- 1. NOVA VARIÁVEL DE ESTADO ---
        # Controla como a lista principal deve ser ordenada
        self.modo_ordenacao = "Por ID"
        # --- FIM DA MUDANÇA ---
        
        self.grid_columnconfigure(0, weight=1) 
        self.grid_columnconfigure(1, weight=1) 
        self.grid_rowconfigure(0, weight=0)    
        self.grid_rowconfigure(1, weight=1)    
        self.grid_rowconfigure(2, weight=0)    

        # 1. Barra de Busca
        self.entry_busca = ctk.CTkEntry(self, placeholder_text="Buscar por nome ou ID...")
        self.entry_busca.grid(row=0, column=0, columnspan=2, padx=10, pady=10, sticky="ew")
        self.entry_busca.bind("<KeyRelease>", self.filtrar_chamados)

        # 2. Frame da Lista de Chamados (Esquerda)
        frame_esquerda = ctk.CTkFrame(self)
        frame_esquerda.grid(row=1, column=0, rowspan=2, padx=10, pady=10, sticky="nsew")
        frame_esquerda.grid_rowconfigure(1, weight=1)
        frame_esquerda.grid_columnconfigure(0, weight=1)
        
        # --- MUDANÇA: 'label_titulo_lista' agora é um atributo 'self' ---
        # Para que possamos mudar seu texto
        self.label_titulo_lista = ctk.CTkLabel(frame_esquerda, 
                                               text="Chamados Ordenados por ID", 
                                               font=ctk.CTkFont(weight="bold"))
        self.label_titulo_lista.grid(row=0, column=0, padx=10, pady=10)
        # --- FIM DA MUDANÇA ---

        self.frame_lista_chamados = ctk.CTkScrollableFrame(frame_esquerda)
        self.frame_lista_chamados.grid(row=1, column=0, padx=10, pady=10, sticky="nsew")

        # 4. Botões de Ação (Abaixo da lista)
        frame_botoes = ctk.CTkFrame(frame_esquerda, fg_color="transparent")
        frame_botoes.grid(row=2, column=0, pady=10)
        frame_botoes.grid_columnconfigure(0, weight=1)
        frame_botoes.grid_columnconfigure(1, weight=1)

        self.btn_inserir = ctk.CTkButton(frame_botoes, text="Inserir Chamado", command=self.abrir_tela_inserir)
        self.btn_inserir.grid(row=0, column=0, padx=5)

        self.btn_remover = ctk.CTkButton(frame_botoes, text="Remover Chamado", fg_color="red", hover_color="darkred", command=self.remover_chamado_selecionado)
        self.btn_remover.grid(row=0, column=1, padx=5)

        
        # 3. Frame de Detalhes (Direita)
        frame_direita_detalhes = ctk.CTkFrame(self, fg_color="transparent")
        frame_direita_detalhes.grid(row=1, column=1, padx=10, pady=10, sticky="nsew")
        frame_direita_detalhes.grid_columnconfigure(0, weight=1)
        frame_direita_detalhes.grid_rowconfigure(0, weight=1) 
        
        frame_detalhes_interno = ctk.CTkFrame(frame_direita_detalhes, border_width=2)
        frame_detalhes_interno.grid(row=0, column=0, sticky="nsew")
        
        fonte_detalhes = ctk.CTkFont(size=16)
        
        self.label_nome_detalhe = ctk.CTkLabel(frame_detalhes_interno, text="Nome: (selecione um chamado)", anchor="w", font=fonte_detalhes)
        self.label_nome_detalhe.pack(pady=10, padx=10, fill="x")

        self.label_desc_detalhe = ctk.CTkLabel(frame_detalhes_interno, text="Descrição: (selecione um chamado)", anchor="w", font=fonte_detalhes)
        self.label_desc_detalhe.pack(pady=10, padx=10, fill="x")

        self.label_prioridade_detalhe = ctk.CTkLabel(frame_detalhes_interno, text="Prioridade: (selecione um chamado)", anchor="w", font=fonte_detalhes)
        self.label_prioridade_detalhe.pack(pady=10, padx=10, fill="x")

        # 5. FRAME PARA OS BOTÕES DE EXIBIÇÃO (Direita, Abaixo)
        frame_direita_botoes_extra = ctk.CTkFrame(self, fg_color="transparent")
        frame_direita_botoes_extra.grid(row=2, column=1, padx=10, pady=10, sticky="s")
        
        # --- 2. ADICIONAR O SELETOR DE ORDENAÇÃO ---
        label_ordenar = ctk.CTkLabel(frame_direita_botoes_extra, text="Ordenar lista por:")
        label_ordenar.pack()

        self.seletor_ordenacao = ctk.CTkSegmentedButton(frame_direita_botoes_extra,
                                                        values=["Por ID", "Por Prioridade"],
                                                        command=self.mudar_modo_ordenacao)
        self.seletor_ordenacao.set("Por ID") # Define o valor inicial
        self.seletor_ordenacao.pack(pady=(5, 15))
        # --- FIM DA MUDANÇA ---
        
        # Botão para balancear árvore
        self.btn_balancear = ctk.CTkButton(frame_direita_botoes_extra,
                                           text="Balancear Árvore",
                                           command=self.balancear_arvore)
        self.btn_balancear.pack(pady=5)

        # Exibir árvore
        self.btn_exibir_arvore = ctk.CTkButton(frame_direita_botoes_extra, 
                                               text="Exibir Árvore (por ID)", 
                                               command=self.abrir_tela_arvore)
        self.btn_exibir_arvore.pack(pady=5)
        
        # O botão "Listar por Prioridade" foi REMOVIDO.

        # --- Inicialização ---
        self.atualizar_lista_chamados() # Inicia a lista (vazia)


    # --- 3. NOVA FUNÇÃO DE CALLBACK PARA O SELETOR ---
    def mudar_modo_ordenacao(self, valor_selecionado):
        """
        Chamada quando o usuário clica no seletor "Por ID" ou "Por Prioridade".
        """
        print(f"Modo de ordenação alterado para: {valor_selecionado}")
        self.modo_ordenacao = valor_selecionado
        
        # Atualiza o título da lista
        if self.modo_ordenacao == "Por ID":
            self.label_titulo_lista.configure(text="Chamados Ordenados por ID")
        else:
            self.label_titulo_lista.configure(text="Chamados Ordenados por Prioridade")
            
        # Limpa a busca e atualiza a lista com a nova ordenação
        self.entry_busca.delete(0, 'end')
        self.atualizar_lista_chamados()
    # --- FIM DA MUDANÇA ---

    # --- 4. FUNÇÃO 'atualizar_lista_chamados' MODIFICADA ---
    def atualizar_lista_chamados(self, filtro_texto=None):
        """
        Limpa e recria a lista de botões, respeitando
        o 'self.modo_ordenacao' (ID ou Prioridade).
        """
        # 1. Limpa a lista antiga
        for widget in self.frame_lista_chamados.winfo_children():
            widget.destroy()

        # 2. Decide qual método de ordenação usar
        if self.modo_ordenacao == "Por ID":
            lista_de_nodes = self.arvore.obter_nodes_em_ordem()
        else:
            lista_de_nodes = self.arvore.obter_nodes_por_prioridade()

        # 3. Filtra a lista (se um texto de busca foi fornecido)
        if filtro_texto:
            filtro_texto = filtro_texto.lower()
            lista_filtrada = []
            for node in lista_de_nodes:
                if filtro_texto in node.nome.lower() or filtro_texto in str(node.id):
                    lista_filtrada.append(node)
            lista_de_nodes = lista_filtrada # Usa a lista filtrada

        # 4. Cria os botões para cada nó
        for node in lista_de_nodes:
            
            # Muda o texto do botão baseado na ordenação
            if self.modo_ordenacao == "Por ID":
                texto_btn = f"ID: {node.id} | Nome: {node.nome}"
            else:
                texto_btn = f"P: {node.prioridade} | Nome: {node.nome} (ID: {node.id})"
                
            btn = ctk.CTkButton(self.frame_lista_chamados, 
                                text=texto_btn, 
                                fg_color="gray",
                                command=lambda n=node: self.exibir_detalhes(n))
            btn.pack(fill="x", padx=5, pady=2)
    # --- FIM DA MUDANÇA ---

    def filtrar_chamados(self, evento):
        filtro = self.entry_busca.get()
        self.atualizar_lista_chamados(filtro_texto=filtro)

    def exibir_detalhes(self, node):
        self.node_selecionado = node
        self.label_nome_detalhe.configure(text=f"Nome: {node.nome}")
        self.label_desc_detalhe.configure(text=f"Descrição: {node.desc}", wraplength=300, justify="left")
        self.label_prioridade_detalhe.configure(text=f"Prioridade: {node.prioridade}")
        print(f"Chamado selecionado: [{node.id}] {node.nome}")

    def limpar_detalhes(self):
        self.node_selecionado = None
        self.label_nome_detalhe.configure(text="Nome: (selecione um chamado)")
        self.label_desc_detalhe.configure(text="Descrição: (selecione um chamado)")
        self.label_prioridade_detalhe.configure(text="Prioridade: (selecione um chamado)")

    def abrir_tela_inserir(self):
        if not hasattr(self, 'janela_inserir') or \
           not self.janela_inserir.winfo_exists():
            
            self.janela_inserir = TelaInserir(master=self, 
                                              arvore=self.arvore, 
                                              callback_atualizar=self.atualizar_lista_chamados)
        else:
            self.janela_inserir.focus() 

    def abrir_tela_arvore(self):
        if not hasattr(self, 'janela_arvore') or \
           not self.janela_arvore.winfo_exists():
            
            self.janela_arvore = TelaArvore(master=self, 
                                            raiz=self.arvore.raiz)
        else:
            self.janela_arvore.focus()
            
    # --- 5. FUNÇÃO 'abrir_tela_prioridade' REMOVIDA ---
    # Ela não é mais necessária.
    # --- FIM DA MUDANÇA ---

    def remover_chamado_selecionado(self):
        if self.node_selecionado:
            id_para_remover = self.node_selecionado.id
            print(f"Removendo nó ID: {id_para_remover}...")
            
            self.arvore._excluir_node(id_para_remover)
            
            self.limpar_detalhes()
            # A 'atualizar_lista_chamados' vai respeitar a ordenação atual
            self.atualizar_lista_chamados() 
            self.entry_busca.delete(0, 'end') 
            print("Remoção concluída.")
        else:
            print("Nenhum chamado selecionado para remover.")
    
    # --- Balancear ---
    def balancear_arvore(self):
        #Chama o método de balanceamento da árvore e atualiza a lista de chamados
        self.arvore.balancear()
        print("Árvore balanceada com sucesso!")
        self.atualizar_lista_chamados()



if __name__ == "__main__":
    app = App()
    app.mainloop()