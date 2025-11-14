import customtkinter as ctk

# --- Constantes para o Desenho ---
# Você pode ajustar esses valores para mudar a aparência
RAIO_NO = 21       # Raio do círculo do nó (em pixels)
DIST_V = 60        # Distância vertical entre os níveis da árvore
COR_NO = "#3498db"  # Cor dos círculos (azul)
COR_LINHA = "#95a5a6" # Cor das linhas (cinza)
COR_TEXTO = "white"   # Cor do texto (ID) dentro do nó

class TelaArvore(ctk.CTkToplevel):
    """
    Janela pop-up que desenha um "snapshot" da árvore binária
    usando um CTkCanvas.
    """
    
    def __init__(self, master, raiz):
        """
        Inicializador da janela.
        
        :param master: A janela principal (App) que abriu esta.
        :param raiz: O nó raiz (self.arvore.raiz) da árvore a ser desenhada.
        """
        super().__init__(master)
        self.title("Visualização da Árvore Binária")
        self.geometry("800x600") # Janela grande para a árvore caber
        self.transient(master)  # Mantém esta janela à frente da principal
        self.grab_set()         # Impede interação com a janela principal
        
        self.raiz = raiz

        # Cria o Canvas (a "tela" de desenho)
        # O canvas terá um fundo escuro para combinar com o tema
        self.canvas = ctk.CTkCanvas(self, bg="#2b2b2b", highlightthickness=0)
        self.canvas.pack(fill="both", expand=True, padx=10, pady=10)

        # Espera a janela ser criada e desenha a árvore
        # Usamos .after() para garantir que o canvas já tenha dimensões
        self.after(100, self.desenhar_arvore)

    def desenhar_arvore(self):
        """
        Limpa o canvas e inicia o processo recursivo de desenho.
        """
        self.canvas.delete("all") # Limpa qualquer desenho anterior

        # Pega as dimensões REAIS do canvas (após ele ser exibido)
        largura = self.canvas.winfo_width()

        if self.raiz is None:
            self.canvas.create_text(largura / 2, 50, 
                                    text="🌱 Árvore vazia.", 
                                    font=("Arial", 16), 
                                    fill=COR_LINHA)
        else:
            # Inicia o desenho recursivo
            # dx é a distância horizontal, que diminui a cada nível
            self._desenhar_no_recursivo(self.raiz, x=largura / 2, y=50, dx=largura / 4)

    def _desenhar_no_recursivo(self, node, x, y, dx):
        """
        Função recursiva que desenha um nó e seus filhos.
        
        :param node: O nó atual (da sua classe Node)
        :param x: Posição X central para desenhar este nó
        :param y: Posição Y central para desenhar este nó
        :param dx: Deslocamento horizontal para os filhos
        """
        
        # 1. Desenha o filho esquerdo (se existir)
        if node.esquerda:
            x_esq = x - dx
            y_esq = y + DIST_V
            # Desenha a linha conectora
            self.canvas.create_line(x, y, x_esq, y_esq, fill=COR_LINHA, width=2)
            # Chama a recursão para o filho
            self._desenhar_no_recursivo(node.esquerda, x_esq, y_esq, dx / 2)

        # 2. Desenha o filho direito (se existir)
        if node.direita:
            x_dir = x + dx
            y_dir = y + DIST_V
            # Desenha a linha conectora
            self.canvas.create_line(x, y, x_dir, y_dir, fill=COR_LINHA, width=2)
            # Chama a recursão para o filho
            self._desenhar_no_recursivo(node.direita, x_dir, y_dir, dx / 2)
            
        # 3. Desenha o nó atual (círculo e texto)
        # (Desenhamos por último para que o círculo fique "por cima" das linhas)
        self.canvas.create_oval(x - RAIO_NO, y - RAIO_NO, 
                                x + RAIO_NO, y + RAIO_NO, 
                                fill=COR_NO, outline=COR_NO)
        
        self.canvas.create_text(x, y, 
                                text=str(node.id), 
                                font=("Arial", 12, "bold"), 
                                fill=COR_TEXTO)