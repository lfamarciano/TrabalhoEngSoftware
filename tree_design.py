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

class DecisionNode(Node):    
    pass

class LeafNode(Node):
    pass

