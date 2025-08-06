from collections import deque
from math import ceil

class BTreeNode:
    def __init__(self, t, leaf=False):
        self.t = t  # grado mínimo
        self.leaf = leaf
        self.keys = []  # claves en el nodo
        self.children = []  # referencias a hijos

    def insert_non_full(self, key):
        i = len(self.keys) - 1
        if self.leaf:
            self.keys.append(0)
            while i >= 0 and key < self.keys[i]:
                self.keys[i + 1] = self.keys[i]
                i -= 1
            self.keys[i + 1] = key
        else:
            while i >= 0 and key < self.keys[i]:
                i -= 1
            i += 1
            if len(self.children[i].keys) == 2 * self.t - 1:
                self.split_child(i)
                if key > self.keys[i]:
                    i += 1
            self.children[i].insert_non_full(key)

    def split_child(self, i):
        t = self.t
        y = self.children[i]
        z = BTreeNode(t, y.leaf)
        mid_key = y.keys[t - 1]
        z.keys = y.keys[t:]  # claves mayores
        y.keys = y.keys[:t - 1]  # claves menores
        if not y.leaf:
            z.children = y.children[t:]
            y.children = y.children[:t]
        self.children.insert(i + 1, z)
        self.keys.insert(i, mid_key)
        
    def traverse_inorder(self):
        for i in range(len(self.keys)):
            if not self.leaf:
                self.children[i].traverse_inorder()
            student = self.keys[i]
            print(f'Clave: {student.clave}, Nombre: {student.nombre}, Edad: {student.edad}')
        if not self.leaf:
            self.children[-1].traverse_inorder()

    def collect_levels(self):
        result = []
        queue = deque([(self, 0)])
        while queue:
            node, level = queue.popleft()
            if len(result) <= level:
                result.append([])
            result[level].append(node)
            for child in node.children:
                queue.append((child, level + 1))
        return result