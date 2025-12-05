from tree_design import (
    DecisionNode,
    LeafNode,
    PrintStructureVisitor,
    CountLeavesVisitor,
    TreeBuilder,
    SplittingState,
    StoppingState,
    PruningState,
)

if __name__ == "__main__":

    print("=== DEMONSTRAÇÃO DO PATTERN STATE (TreeBuilder) ===")

    # Instancia o Builder
    builder = TreeBuilder()
    
    # Simula o ciclo de construção
    builder.run_build_cycle()
    if not isinstance(builder.state, StoppingState): # se o estado atual não é Stopping, transiciona para Stopping
        builder.transition_to(StoppingState())
    builder.run_build_cycle()
    builder.run_build_cycle()

    print("\n=== CONSTRUÇÃO DA ESTRUTURA (COMPOSITE) ===")
    # Cria a árvore manualmente
    root = DecisionNode("É chovendo?")
    
    left_branch = DecisionNode("Tem guarda-chuva?")
    right_branch = LeafNode("Ficar em casa")
    
    root.add_child(left_branch)
    root.add_child(right_branch)
    
    leaf_yes = LeafNode("Sair com guarda-chuva")
    leaf_no = LeafNode("Ficar em casa")
    
    left_branch.add_child(leaf_yes)
    left_branch.add_child(leaf_no)
    
    print("Árvore montada com sucesso usando Composite.")
    print()
    print("\n=== DEMONSTRAÇÃO DO ITERATOR ===")
    print("Navegando pela árvore (Pre-Order):")
    iterator = iter(root) # Usa o __iter__ que chama PreOrderIterator
    
    for node in iterator:
        print(f" >> {node}")

    print("\n=== DEMONSTRAÇÃO DO VISITOR ===")
    
    print("--- Visitor 1: Imprimir Estrutura ---")
    printer = PrintStructureVisitor()
    # Recria o iterador pois o anterior foi consumido
    for node in root: 
        node.accept(printer)
        
    print("\n--- Visitor 2: Contar Folhas ---")
    counter = CountLeavesVisitor()
    for node in root:
        node.accept(counter)
        
    print(f"\nRESULTADO FINAL: A árvore possui {counter.count} folhas.")
