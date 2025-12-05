from tkinter import N
from tree_design import (
    DecisionNode,
    LeafNode,
    PrintStructureVisitor,
    CountLeavesVisitor,
)

if __name__ == "__main__":
    root = DecisionNode("Feature 1")
    root.add_child(LeafNode("Predição 1"))
    root.add_child(DecisionNode("Feature 2"))
    root.add_child(LeafNode("Predição 2"))

    print(root)