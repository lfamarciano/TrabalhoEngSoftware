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
    builder = TreeBuilder()

    builder.run_build_cycle() 
    if not isinstance(builder.state, StoppingState):
        builder.transition_to(StoppingState()) 
    builder.run_build_cycle() 
    builder.run_build_cycle()

    print(50*'=')

    root = DecisionNode("Está chovendo?")
    
    left_branch = DecisionNode("Tem guarda-chuva?")
    right_branch = LeafNode("Ficar em casa")
    
    root.add_child(left_branch)
    root.add_child(right_branch)
    
    leaf_yes = LeafNode("Sair com guarda-chuva")
    leaf_no = LeafNode("Ficar em casa")
    
    left_branch.add_child(leaf_yes)
    left_branch.add_child(leaf_no)
    
    print("Árvore montada com sucesso usando Composite.")

    print("\n=== DEMONSTRAÇÃO DO ITERATOR ===")
    print("Navegando pela árvore (Pre-Order):")
    iterator = iter(root) 
    
    for node in iterator:
        print(f" >> {node}")

    print('=== VISITORS ===')
    print("--- Visitor 1: Imprimir Estrutura ---")
    printer = PrintStructureVisitor()
    # Recriando o iterador pois o anterior foi consumido
    for node in root: 
        node.accept(printer)
        
    print("\n--- Visitor 2: Contar Folhas ---")
    counter = CountLeavesVisitor()
    for node in root:
        node.accept(counter)
        
    print(f"\nRESULTADO FINAL: A árvore possui {counter.count} folhas.")
