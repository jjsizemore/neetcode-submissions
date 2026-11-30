class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        # does any course pre-req set contain a cycle
        # map courses to the set of all pre-reqs
        # start with adding pre-req pairs

        # loop through all courses, dfs reqs for each
        # append reqs to reqMap for start
        # if a req is a req for itself, we can return False
        # if not, dfs will terminate itself

        reqs = {}
        for course, req in prerequisites:
            if course not in reqs:
                reqs[course] = list()
            reqs[course].append(req)

        def dfs(course: int, curReqs: set):
            nonlocal reqs

            # cycle detected
            if course in curReqs:
                return False
            
            if course not in reqs:
                return True

            curReqs.add(course)

            for req in reqs[course]:
                if not dfs(req, curReqs):
                    return False
            curReqs.remove(course)
            reqs[course] = []
            return True


        for course in range(numCourses):
            if not dfs(course, set()):
                return False
        return True