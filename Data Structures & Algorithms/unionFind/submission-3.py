class UnionFind:
    
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]     # for determining root/component
        self.num_components = n                 
        self.size = [1] * n                     # sizes of components keyed by root

    def find(self, x: int) -> int:
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def isSameComponent(self, x: int, y: int) -> bool:
        return self.find(x) == self.find(y)

    def union(self, x: int, y: int) -> bool:
        root_x, root_y = self.find(x), self.find(y)
        if root_x == root_y:            # Already same component
            return False
        # union by size
        if self.size[root_x] >= self.size[root_y]:          # y under x
            self.parent[root_y] = root_x
            self.size[root_x] += self.size[root_y]
        else:                                               # x under y
            self.parent[root_x] = root_y
            self.size[root_y] += self.size[root_x]
        self.num_components -= 1
        return True

    def getNumComponents(self) -> int:
        return self.num_components
