class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        #adjacency list  b -> a

        graph = defaultdict(list)
        indegree = [0] * numCourses

        for group in prerequisites:

            prereq = group[1]
            course = group[0]
            graph[prereq].append(course)
            indegree[course] += 1
        

        queue = deque()

        for course in range(numCourses):
            if indegree[course] == 0:
                queue.append(course)

        while len(queue) > 0:

            curr = queue.popleft()

            for i in graph[curr]:

                indegree[i] -= 1

                if indegree[i] == 0:
                    queue.append(i)

        return sum(indegree) == 0
        




        