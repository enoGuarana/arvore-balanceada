class Node:

    def __init__(self, id, prioridade, desc, nome):
        self.id = id
        self.prioridade = prioridade
        self.desc = desc
        self.nome = nome

        self.esquerda = None
        self.direita = None

    def __str__(self):
        return f"[{self.id}]{self.nome}"