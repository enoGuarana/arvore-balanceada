from idGenerator import idGenerator
from Node import Node

class ArvoreBinaria:
    
    def __init__(self, limite):
        self.raiz = None
        self.numero = 0
        self.limite = limite

    def _inserir(self, prioridade, desc, nome): #Insere um novo nó na árvore
        novo_id = idGenerator(self.numero, self.limite)
        novo_node = Node(novo_id, prioridade, desc, nome)
        if (self.raiz is None):
            self.raiz = novo_node
        else:
            self._inserir_recursivo(self.raiz, novo_node)
        self.numero += 1 #Conta quantos nós já foram criados

    def _inserir_recursivo(self, node_atual, node): #Insire um nó recursivamente na árvore
        if (node.id < node_atual.id):
            if(node_atual.esquerda is None):
                node_atual.esquerda = node
            else:
               self._inserir_recursivo(node_atual.esquerda, node)
        elif(node.id > node_atual.id):
            if(node_atual.direita is None):
                node_atual.direita = node
            else:
                self._inserir_recursivo(node_atual.direita, node)

    def _buscar_node(self, busca):
        return self._buscar_node_recursivo(self.raiz, busca)

    def _buscar_node_recursivo(self, node_atual, busca):
        if (node_atual is None):
            return None
        if (node_atual.id == busca):
            return node_atual
        elif(busca < node_atual.id): # Lógica de busca corrigida
            return self._buscar_node_recursivo(node_atual.esquerda, busca)
        else:
            return self._buscar_node_recursivo(node_atual.direita, busca)

    def _buscar_com_pai(self, id_busca):
        pai = None
        node_atual = self.raiz
        while node_atual is not None:
            if (node_atual.id == id_busca):
                return pai, node_atual
            elif (id_busca < node_atual.id): 
                pai = node_atual
                node_atual = node_atual.esquerda
            else: 
                pai = node_atual
                node_atual = node_atual.direita
        return None, None # Não encontrou
            
        
    def _excluir_node(self, id_para_excluir):
        pai, alvo = self._buscar_com_pai(id_para_excluir)

        if (alvo is None):
            print(f"Alvo com ID {id_para_excluir} não encontrado para exclusão.")
            return "Alvo não encontrado"
        
        # --- Caso 1: Nó não tem filhos (é uma folha) ---
        if (alvo.esquerda is None and alvo.direita is None):
            if (pai is None):
                self.raiz = None # É a raiz
                
                # --- CORREÇÃO APLICADA AQUI ---
                # Se a raiz for removida (e for um nó folha),
                # a árvore fica vazia. Devemos zerar o contador!
                self.numero = 0 
                # --- FIM DA CORREÇÃO ---
                
            elif (pai.esquerda == alvo):
                pai.esquerda = None # É filho esquerdo
            else:
                pai.direita = None # É filho direito
        
        # --- Caso 2: Nó tem UM filho ---
        elif (alvo.esquerda is None or alvo.direita is None):
            filho = alvo.esquerda if alvo.esquerda else alvo.direita
            if (pai is None):
                self.raiz = filho # O filho vira a raiz
            elif (pai.esquerda == alvo):
                pai.esquerda = filho 
            else:
                pai.direita = filho 
        
        # --- Caso 3: Nó tem DOIS filhos ---
        else:
            sucessor_pai = alvo
            sucessor = alvo.direita
            # encontra o menor nó da subárvore direita
            while sucessor.esquerda:
                sucessor_pai = sucessor
                sucessor = sucessor.esquerda

            # remove o sucessor real
            if sucessor_pai.esquerda == sucessor:
                sucessor_pai.esquerda = sucessor.direita
            else:
                sucessor_pai.direita = sucessor.direita
            
            if pai is None:
                self.raiz = sucessor
            elif pai.esquerda == alvo:
                pai.esquerda = sucessor
            else:
                pai.direita = sucessor
            
            sucessor.esquerda = alvo.esquerda
            sucessor.direita = alvo.direita

    # --- MÉTODOS PARA A INTERFACE ---

    def obter_nodes_em_ordem(self):
        lista_nodes = []
        self._em_ordem_recursivo(self.raiz, lista_nodes)
        return lista_nodes

    def _em_ordem_recursivo(self, node_atual, lista):
        if node_atual is not None:
            self._em_ordem_recursivo(node_atual.esquerda, lista) 
            lista.append(node_atual)                            
            self._em_ordem_recursivo(node_atual.direita, lista)  


    ##### Balanceamento #####

    def balancear(self):
        # Pega todos os nós em ordem
        lista_nodes = self.obter_nodes_em_ordem()

        # Reorganiza a árvore 
        self.raiz = self._construir_balanceada(lista_nodes)

    def _construir_balanceada(self, lista):
        if not lista:
            return None
        meio = len(lista) // 2
        node = lista[meio]

        node.esquerda = self._construir_balanceada(lista[:meio])
        node.direita = self._construir_balanceada(lista[meio+1:])

        return node

    # --- Métodos de Debug (opcionais) ---

    def percorrer_pre_ordem(self):
        lista_de_nodes = []
        self._pre_ordem_recursivo(self.raiz, lista_de_nodes)
        for node in lista_de_nodes:
            print(f"[{node.id}] {node.nome}")
        
    
    def _pre_ordem_recursivo(self, node_atual, lista):
        if(node_atual is not None):
            lista.append(node_atual)
            self._pre_ordem_recursivo(node_atual.esquerda, lista)
            self._pre_ordem_recursivo(node_atual.direita, lista)

    # --- NOVO MÉTODO PARA A OPERAÇÃO 5 (EXTRA) ---

    def obter_nodes_por_prioridade(self):
        """
        Percorre a árvore e retorna uma lista de nós ordenada
        por prioridade (1, 2, 3...).
        
        Esta é a implementação "acadêmica" que percorre a árvore
        e filtra em "baldes" (buckets).
        """
        # 1. Cria os "baldes" (buckets)
        baldes = {
            1: [],
            2: [],
            3: [],
            # Um balde "outros" por segurança, caso exista prioridade 4, 5 etc.
            'outros': [] 
        }
        
        # 2. Inicia o percurso recursivo para preencher os baldes
        self._percorrer_e_filtrar_recursivo(self.raiz, baldes)
        
        # 3. Combina as listas dos baldes na ordem correta
        lista_ordenada = baldes[1] + baldes[2] + baldes[3]
        
        # Adiciona quaisquer prioridades inesperadas no final
        lista_ordenada.extend(baldes['outros'])
        
        return lista_ordenada

    def _percorrer_e_filtrar_recursivo(self, node_atual, baldes):
        """
        Função auxiliar que percorre a árvore (pré-ordem)
        e adiciona os nós aos seus respectivos baldes.
        """
        if node_atual is None:
            return

        # 1. Processa o nó atual (Raiz)
        prioridade = node_atual.prioridade
        if prioridade in baldes:
            baldes[prioridade].append(node_atual)
        else:
            # Se for uma prioridade 4, 5, etc.
            baldes['outros'].append(node_atual)
            
        # 2. Vai para a esquerda (Esquerda)
        self._percorrer_e_filtrar_recursivo(node_atual.esquerda, baldes)
        
        # 3. Vai para a direita (Direita)
        self._percorrer_e_filtrar_recursivo(node_atual.direita, baldes)

    # --- FIM DO NOVO MÉTODO ---
    def _exibir_arvore(self, node=None, nivel=0, lado="raiz"):
        if node is None:
            if nivel == 0:
                node = self.raiz
                if node is None:
                    print("🌱 Árvore vazia.")
                    return
            else:
                return
        self._exibir_arvore(node.direita, nivel + 1, "D")
        print("    " * nivel + f"└── [{node.id}] {node.nome} ({lado})")
        self._exibir_arvore(node.esquerda, nivel + 1, "E")