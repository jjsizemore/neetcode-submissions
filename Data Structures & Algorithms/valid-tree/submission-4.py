class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        if len(edges) != n - 1:             # valid tree with n nodes has n - 1 edges
            return False

        adj = {v: [] for v in range(n)}     # adj edge list for every vertex
        seen = set()                        # cycle detection

        for v1, v2 in edges:
            adj[v1].append(v2)
            adj[v2].append(v1)
            
        # explores all neighbors of cur node except prev node
        def dfs(cur: int, prev: int) -> bool:
            if cur in seen:                 # cycle
                return False

            seen.add(cur)

            for nei in adj[cur]:
                if nei == prev:
                    continue
                if not dfs(nei, cur):
                    return False
            return True

        dfs(0, -1)                           # use -1 as prev since vertex -1 doesn't exist, won't affect logic
        return len(seen) == n

        # Time  O(V + E)
        # Space O(V + E)