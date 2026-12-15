from collections import defaultdict, deque
from typing import List

class Solution:
    def checkIfPrerequisite(self, numCourses: int, prerequisites: List[List[int]], queries: List[List[int]]) -> List[bool]:
        preqMap = defaultdict(list)
        for pre, course in prerequisites:
            preqMap[course].append(pre)

        res = []
        for potential_pre, checking in queries:
            visited = set()
            queue = deque([checking])
            found = False

            while queue:
                cur = queue.popleft()
                if cur == potential_pre:
                    found = True
                    break
                for pre in preqMap[cur]:
                    if pre not in visited:
                        visited.add(pre)
                        queue.append(pre)

            res.append(found)

        return res