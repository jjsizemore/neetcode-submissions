class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:
        # DSU Union-Find

        parent = list(range(len(edges) + 1))
        size = [1] * (len(edges) + 1)

        def union(x: int, y: int) -> bool:
            root_x, root_y = find(x), find(y)
            if root_x == root_y:
                return False

            if size[root_y] > size[root_x]:         # if y bigger, swap
                root_x, root_y = root_y, root_x 
            
            parent[root_y] = root_x                 # always put y under x
            size[root_x] += size[root_y]
            return True

        def find(x: int) -> int:
            if x != parent[x]:
                parent[x] = find(parent[x])
            return parent[x]

        res = []

        for edge in edges:
            ai, bi = edge
            root_a, root_b = find(ai), find(bi)

            if not union(ai, bi):
                return edge

        return res