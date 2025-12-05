from abc import ABC, abstractmethod

# COMPOSITE

class Node(ABC):
    """Componente abstrato do nó da árvore de decisão."""
    @abstractmethod
    def accept(self, visitor):
        pass

    @abstractmethod
    def __str__(self):
        pass

    def __iter__(self):
        return PreOrderIterator(self)

class DecisionNode(Node):    
    pass

class LeafNode(Node):
    pass

# ITERATOR

class PreOrderIterator:
    """Iterador que percorre a árvore em Pre-Order (Raiz -> Filhos)."""
    
    def __init__(self, root):
        self.stack = [root]

    def __iter__(self):
        return self

    def __next__(self):
        if not self.stack:
            raise StopIteration
        
        current = self.stack.pop()
        
        # se for DecisionNode, adiciona os filhos na pilha
        # inverte a ordem para que o primeiro filho seja processado primeiro na pilha
        if isinstance(current, DecisionNode):
            for child in reversed(current.children):
                self.stack.append(child)
                
        return current
