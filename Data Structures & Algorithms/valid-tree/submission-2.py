class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        # Valid tree: undirected graph with no cycles

        # A valid tree with n nodes must have exactly n - 1 edges
        if len(edges) != n - 1:
            return False

        adj = [[] for i in range(n)]

        for src, dest in edges:
            adj[src].append(dest)
            adj[dest].append(src)

        seen = set()

        def dfs(node: int, prev: int) -> bool:
            if node in seen:
                return False

            seen.add(node)

            for nei in adj[node]:
                if nei == prev:
                    continue
                if not dfs(nei, node):
                    return False
            return True

        if not dfs(0, -1):
            return False

        return len(seen) == n
