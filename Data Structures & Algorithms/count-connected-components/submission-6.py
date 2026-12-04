class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        # start: no edges, n components
        # use DSU Union Find

        parent = [i for i in range(n)]
        num_components = n
        size = [1] * n

        # union find
        def find(x: int) -> int:
            if x != parent[x]:
                parent[x] = find(parent[x])     # recurse up to root
            return parent[x]

        def union(x: int, y: int) -> bool:
            root_x, root_y = find(x), find(y)
            if root_x == root_y:                # same component
                return False

            if size[root_x] >= size[root_y]:    # y goes under x
                size[root_x] += size[root_y]
                parent[root_y] = root_x
            else:                               # x goes under y
                size[root_y] += size[root_x]
                parent[root_x] = root_y

            nonlocal num_components
            num_components -= 1

            return True

        for u, v in edges:
            union(u, v)

        return num_components
