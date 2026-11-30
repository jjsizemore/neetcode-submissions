class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        reqs = {i: [] for i in range(numCourses)}
        for course, req in prerequisites:
            reqs[course].append(req)

        visiting = set()

        def dfs(course: int) -> bool:
            if course in visiting:      # cycle
                return False
            if reqs[course] == []:      # already verified or no pre-reqs
                return True

                                        # backtracking:
            visiting.add(course)        # choose current course

            for pre in reqs[course]:    # explore req trees
                if not dfs(pre):
                    return False
            visiting.remove(course)     # unchoose current course
            
            reqs[course] = []           # memoize: no cycle below this course
            return True


        return all(dfs(c) for c in range(numCourses))
