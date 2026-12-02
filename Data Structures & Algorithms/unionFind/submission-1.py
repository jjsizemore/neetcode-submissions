class UnionFind:
    
    def __init__(self, n: int):
        self.parent = [i for i in range(n)]
        self.num_components = n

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
        # move y to be under x
        self.parent[root_y] = self.parent[x]
        self.num_components -= 1
        return True

    def getNumComponents(self) -> int:
        return self.num_components
