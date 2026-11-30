class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        # Have to track a list for the valid order
        # Otherwise, same as checking if the pre-reqs are valid
        # Check for a cycle in the reqs of each course 0...numCourses-1
        # Maintain a list of taken courses for cycle detection and retVal
        # maintain a map of courses to reqs lists
        # iterate through courses, dfs in
        # if no cycle, we will have a valid sequence for that path
        # at each recurse, if children are valid, cur can be appended to res

        reqs = [[] for _ in range(numCourses)]  # track all prereqs for a given course

        res = []
        seen, valid = set(), set()              # cycle detection, memoized done+added
        
        for crs, pre in prerequisites:
            reqs[crs].append(pre)

        def dfs(crs: int) -> bool:              # If false, invalid
            if crs in seen:
                return False
            if crs in valid:
                return True

            seen.add(crs)

            for pre in reqs[crs]:
                if not dfs(pre):
                    return False

            seen.remove(crs)
            valid.add(crs)
            res.append(crs)
            return True

        for c in range(numCourses):
            if not dfs(c):
                return []
        
        return res

        # Time  O(V + E)
        # Space O(V + E)
