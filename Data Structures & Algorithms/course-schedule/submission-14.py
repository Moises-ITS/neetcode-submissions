class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        adj = defaultdict(list)
        inDegree = [0] * numCourses
        for course, pre in prerequisites:
            adj[pre].append(course)
            inDegree[course] += 1

        q = deque(c for c in range(numCourses) if inDegree[c] == 0)
        time = 0

        while q:
            time += 1
            course = q.popleft()
            for nei in adj[course]:
                inDegree[nei] -= 1
                if inDegree[nei] == 0:
                    q.append(nei)
        return time == numCourses
                