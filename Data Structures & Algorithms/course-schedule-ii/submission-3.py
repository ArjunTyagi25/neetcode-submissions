class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        prereq_map = { i : [] for i in range(numCourses) }
        inDegree = [0] * numCourses
        for a,b in prerequisites:
            prereq_map[b].append(a)
            inDegree[a] += 1
        
        q = deque()
        doneCourses = set()
        for course in range(numCourses):
            if inDegree[course] == 0:
                q.append(course)
                # doneCourses.add(course)

        res = []
        while q:
            course = q.popleft()
            res.append(course)

            for nextCourse in prereq_map[course]:
                inDegree[nextCourse] -= 1

                if inDegree[nextCourse] == 0:
                    q.append(nextCourse)

        if len(res) == numCourses:
            return res
        return []