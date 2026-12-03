
from collections import deque

class Solution:
    def sortItems(self, n: int, m: int, group: list[int], beforeItems: list[list[int]]) -> list[int]:

        # Give a unique group ID to items with group = -1
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Graphs and indegrees
        groupGraph = [[] for _ in range(m)]
        itemGraph = [[] for _ in range(n)]

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build graphs
        for i in range(n):
            for prev in beforeItems[i]:

                if group[prev] == group[i]:
                    itemGraph[prev].append(i)
                    itemIndegree[i] += 1
                else:
                    groupGraph[group[prev]].append(group[i])
                    groupIndegree[group[i]] += 1

        # Topological sort function
        def topo(graph, indegree):
            q = deque()

            for i in range(len(indegree)):
                if indegree[i] == 0:
                    q.append(i)

            order = []

            while q:
                node = q.popleft()
                order.append(node)

                for nei in graph[node]:
                    indegree[nei] -= 1

                    if indegree[nei] == 0:
                        q.append(nei)

            return order if len(order) == len(indegree) else []

        # Sort groups
        groupOrder = topo(groupGraph, groupIndegree)

        if not groupOrder:
            return []

        # Sort items
        itemOrder = topo(itemGraph, itemIndegree)

        if not itemOrder:
            return []

        # Store items according to their group
        groupItems = [[] for _ in range(m)]

        for item in itemOrder:
            groupItems[group[item]].append(item)

        # Build final answer
        result = []

        for g in groupOrder:
            result.extend(groupItems[g])

        return result
