# IMPORTS
from abc import ABC, abstractmethod

# COMPOSITE PATTERN
# Estrutura dos nós:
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
    """Composite: Nó interno que possui filhos."""
    
    def __init__(self, feature_name):
        self.feature_name = feature_name
        self.children = [] # Lista de filhos

    def add_child(self, node):
        self.children.append(node)

    def accept(self, visitor):
        visitor.visit_decision_node(self)

    def __str__(self):
        return f"[Decision] Divide por: {self.feature_name}"

class LeafNode(Node):
    """Leaf: Nó folha que possui um valor final."""
    
    def __init__(self, value):
        self.value = value

    def accept(self, visitor):
        visitor.visit_leaf_node(self)

    def __str__(self):
        return f"[Leaf] Predição: {self.value}"

# ITERATOR
# Iterador utilizado no Composite Pattern para percorrer a árvore em Pre-Order.
class PreOrderIterator:
    """Iterador que percorre a árvore em Pre-Order."""
    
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

# STATE PATTERN
# Os estados da construção da árvore são definidos pelo State Pattern.
class BuilderState(ABC):
    """Interface para os Estados de Construção."""
    
    @abstractmethod
    def handle(self, builder):
        pass

class SplittingState(BuilderState):
    """Estado onde a árvore está crescendo/dividindo."""
    def handle(self, builder):
        print("ESTADO ATUAL: Splitting (Dividindo dados...)")
        print("-> Mock: Calculando Ganho de Informação fictício...")
        # simula a decisão de parar ou continuar
        import random
        if random.choice([True, False]): 
            builder.transition_to(StoppingState())
        else:
            print("-> Continuando divisão...")

class StoppingState(BuilderState):
    """Estado de parada (criando folhas)."""
    def handle(self, builder):
        print("ESTADO ATUAL: Stopping (Critério de parada atingido)")
        print("-> Mock: Criando nó folha final.")
        builder.transition_to(PruningState())

class PruningState(BuilderState):
    """Estado de poda (otimização)."""
    def handle(self, builder):
        print("ESTADO ATUAL: Pruning (Podando árvore...)")
        print("-> Mock: Removendo ramos desnecessários.")
        # fim do processo
        print("-> Construção finalizada.")

class TreeBuilder:
    """Contexto do State Pattern."""
    
    def __init__(self):
        self.state = SplittingState() # estado inicial
    
    def transition_to(self, state):
        print(f"--- Transição de Estado: {type(self.state).__name__} -> {type(state).__name__} ---")
        self.state = state

    def run_build_cycle(self):
        """Simula o ciclo de construção delegando ao estado atual."""
        self.state.handle(self)

# VISITOR PATTERN
# Foram implementados dois visitors: um para percorrer a árvore e outro para contar as folhas.
class NodeVisitor(ABC):
    """Interface do Visitor."""
    
    @abstractmethod
    def visit_decision_node(self, node):
        pass

    @abstractmethod
    def visit_leaf_node(self, node):
        pass

class PrintStructureVisitor(NodeVisitor):
    """Apenas imprime a estrutura (Mock de visualização)."""
    
    def visit_decision_node(self, node):
        print(f"VISITANDO NÓ DE DECISÃO: {node.feature_name}")
        # a navegação é feita pelo iterador externo ou recursão manual se necessário
        # neste mock apenas operamos no nó atual.

    def visit_leaf_node(self, node):
        print(f"VISITANDO NÓ FOLHA: Valor {node.value}")

class CountLeavesVisitor(NodeVisitor):
    """Conta quantas folhas existem na árvore."""
    
    def __init__(self):
        self.count = 0

    def visit_decision_node(self, node):
        # nós de decisão não contam como folhas
        pass

    def visit_leaf_node(self, node):
        self.count += 1
        print(f"-> Contabilizando folha com valor {node.value}...")