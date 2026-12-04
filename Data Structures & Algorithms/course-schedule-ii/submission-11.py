class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        #adj[key] = unlocks
        inDegree = [0] * numCourses
        adj = defaultdict(list)
        for course, pre in prerequisites:
            inDegree[course] += 1
            adj[pre].append(course)
        q = deque(c for c in range(numCourses) if inDegree[c] == 0)
        time, res = 0, []
        while q:
            course = q.popleft()
            time += 1
            res.append(course)
            for nei in adj[course]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)
        return res if time == numCourses else [] 