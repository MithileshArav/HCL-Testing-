# Problem: Detect Cycle in Module Dependency Graph
# Platform: HackerRank
# Concept: Graph, DFS, 3-Color Cycle Detection
#
# Given directed edges representing module dependencies,
# detect if there is a circular dependency (cycle).

from collections import defaultdict

def detect_cycle(num_modules, dependencies):
    graph = defaultdict(list)
    for u, v in dependencies:
        graph[u].append(v)

    WHITE, GRAY, BLACK = 0, 1, 2
    color = [WHITE] * num_modules

    def dfs(node):
        color[node] = GRAY
        for neighbor in graph[node]:
            if color[neighbor] == GRAY:
                return True   # back edge → cycle found
            if color[neighbor] == WHITE and dfs(neighbor):
                return True
        color[node] = BLACK
        return False

    for i in range(num_modules):
        if color[i] == WHITE:
            if dfs(i):
                return True
    return False

if __name__ == "__main__":
    print(detect_cycle(4, [(0,1),(1,2),(2,0),(3,0)]))  # True  (0→1→2→0)
    print(detect_cycle(4, [(0,1),(1,2),(2,3)]))         # False (no cycle)
    print(detect_cycle(3, [(0,1),(1,2),(2,0)]))         # True
