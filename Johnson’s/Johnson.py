import heapq
import math
from collections import defaultdict


class Graph:
    def __init__(self):
        self.edges = []
        self.vertices = set()

    def add_edge(self, u, v, w):
        self.edges.append((u, v, w))
        self.vertices.add(u)
        self.vertices.add(v)


def bellman_ford(graph, source):
    distance = {v: math.inf for v in graph.vertices}
    distance[source] = 0

    for _ in range(len(graph.vertices) - 1):
        for u, v, w in graph.edges:
            if distance[u] + w < distance[v]:
                distance[v] = distance[u] + w

    # Detect negative cycles
    for u, v, w in graph.edges:
        if distance[u] + w < distance[v]:
            raise ValueError("Graph contains a negative weight cycle")

    return distance


def dijkstra(adj, source):
    pq = [(0, source)]
    distances = {node: math.inf for node in adj}
    distances[source] = 0

    while pq:
        current_dist, u = heapq.heappop(pq)

        if current_dist > distances[u]:
            continue

        for v, weight in adj[u]:
            if current_dist + weight < distances[v]:
                distances[v] = current_dist + weight
                heapq.heappush(pq, (distances[v], v))

    return distances


def johnsons_algorithm(graph):
    # Step 1: Add dummy node
    dummy = "__dummy__"
    graph.vertices.add(dummy)
    for v in graph.vertices:
        if v != dummy:
            graph.edges.append((dummy, v, 0))

    # Step 2: Bellman–Ford
    h = bellman_ford(graph, dummy)

    # Step 3: Reweight edges
    adj = defaultdict(list)
    for u, v, w in graph.edges:
        if u != dummy:
            new_weight = w + h[u] - h[v]
            adj[u].append((v, new_weight))

    # Step 4: Dijkstra from every vertex
    all_pairs = {}
    for u in graph.vertices:
        if u != dummy:
            dist = dijkstra(adj, u)
            all_pairs[u] = {
                v: dist[v] + h[v] - h[u]
                for v in dist
            }

    return all_pairs

# Example usage:
g = Graph()
g.add_edge("A", "B", 1)
g.add_edge("B", "C", -1)
g.add_edge("C", "D", 2)
g.add_edge("A", "D", 4)
g.add_edge("D", "B", 2)

result = johnsons_algorithm(g)

for src in result:
    print(f"From {src}:")
    for dest, dist in result[src].items():
        print(f"  to {dest} = {dist}")
        
        # Expected output:
# From A:
#   to A = 0
#   to B = 1
#   to C = 0
#   to D = 2

# From B:
#   to A = inf
#   to B = 0
#   to C = -1
#   to D = 1

