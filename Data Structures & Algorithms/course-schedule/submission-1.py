class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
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
                doneCourses.add(course)

        while q:
            course = q.popleft()

            for nextCourse in prereq_map[course]:
                inDegree[nextCourse] -= 1

                if inDegree[nextCourse] == 0 and nextCourse not in doneCourses:
                    q.append(nextCourse)
                    doneCourses.add(nextCourse)

        if len(doneCourses) == numCourses:
            return True
        return False


        
