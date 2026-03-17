# Problem: Count Connected Components in Network
# Platform: HackerRank
# Concept: Union-Find (Disjoint Set Union)
#
# Given n nodes and edges in a network graph, count the number
# of connected components using Union-Find with path compression.

def count_connected_components(n, edges):
    parent = list(range(n))

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]  # path compression
            x = parent[x]
        return x

    def union(a, b):
        pa, pb = find(a), find(b)
        if pa != pb:
            parent[pa] = pb

    for a, b in edges:
        union(a, b)

    return len(set(find(i) for i in range(n)))

if __name__ == "__main__":
    print(count_connected_components(5, [[0,1],[1,2],[3,4]]))    # 2
    print(count_connected_components(5, [[0,1],[1,2],[2,3],[3,4]]))  # 1
    print(count_connected_components(4, []))                      # 4
