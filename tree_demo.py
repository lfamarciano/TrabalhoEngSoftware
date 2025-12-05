from tree_design import (
    DecisionNode,
    LeafNode,
    # PrintStructureVisitor,
    # CountLeavesVisitor,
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