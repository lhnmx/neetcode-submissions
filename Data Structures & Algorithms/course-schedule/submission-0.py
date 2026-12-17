from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        preMap = defaultdict(list)

        for crs in prerequisites:
            preMap[crs[1]].append(crs[0])

        visited = set()
        def dfs(course):
            if course in visited:
                return False
            if not preMap[course]:
                return True

            visited.add(course)

            for c in preMap[course]:
                if not dfs(c):
                    return False
            
            visited.remove(course)
            preMap[course] = []
            return True

        for crs in range(numCourses):
            if not dfs(crs):
                return False
        return True


