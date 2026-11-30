class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # Kahn's Algo
        # courses = vertices
        # prereqs = directed edges
        # edge into course = pre-req still needed
        # take courses with no pre-reqs
        # remove taken courses from adj list(s)
        # if all can be taken this way, valid

        indegree = [0] * numCourses  # track to know which to take next
        adj = [[] for i in range(numCourses)]  # track courses that depend on another
        taken = 0

        for dst, src in prerequisites:
            indegree[dst] += 1
            adj[src].append(dst)

        q = deque()

        for c in range(numCourses):
            if indegree[c] == 0:
                q.append(c)

        while q:
            cur = q.popleft()
            taken += 1

            neighbors = adj[cur]

            for nei in neighbors:
                indegree[nei] -= 1

                if indegree[nei] == 0:
                    q.append(nei)
        
        return numCourses == taken        
