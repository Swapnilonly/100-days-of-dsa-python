from collections import defaultdict, deque


class Solution:
    def foreignDictionary(self, words: list[str]) -> str:
        graph = defaultdict(set)
        indegree = {}
        for word in words:
            for ch in word:
                indegree[ch] = 0

        # Build graph
        for i in range(len(words) - 1):
            first = words[i]
            second = words[i + 1]

            # Invalid prefix case
            if len(first) > len(second) and first.startswith(second):
                return ""

            for a, b in zip(first, second):
                if a != b:
                    if b not in graph[a]:
                        graph[a].add(b)
                        indegree[b] += 1
                    break

        # Kahn's BFS
        queue = deque(
            ch for ch in indegree if indegree[ch] == 0
        )

        result = []

        while queue:
            ch = queue.popleft()
            result.append(ch)

            for neighbor in graph[ch]:
                indegree[neighbor] -= 1

                if indegree[neighbor] == 0:
                    queue.append(neighbor)

        # Cycle detection
        if len(result) != len(indegree):
            return ""

        return "".join(result)
