from collections import deque
from math import ceil
from treenode import BTreeNode

class BTree:
    def __init__(self, m):
        self.order = m
        self.t = ceil(m / 2)  # grado mínimo calculado
        self.root = BTreeNode(self.t, True)

    def insert(self, key):
        root = self.root
        if len(root.keys) == 2  * self.t - 1:
            new_root = BTreeNode(self.t, False)
            new_root.children.append(root)
            new_root.split_child(0)
            i = 0
            if key > new_root.keys[0]:
                i += 1
            new_root.children[i].insert_non_full(key)
            self.root = new_root
        else:
            root.insert_non_full(key)

    def traverse_inorder(self):
        print("Recorrido inorden:")
        self.root.traverse_inorder()
        print()

    def display(self):
        print("Visualización por niveles:")
        levels = self.root.collect_levels()
        max_width = len(levels[-1]) * 10
        for level_nodes in levels:
            line = ""
            spacing = max_width // (len(level_nodes) + 1)
            for node in level_nodes:
                node_str = "[" + ", ".join(str(k) for k in node.keys) + "]"
                line += node_str.center(spacing)
            print(line.rstrip())