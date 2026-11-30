# Practical 2: BFS, DFS and Uniform-Cost Search
from collections import deque
import heapq

GRAPH = {
    "Hostel": [("Canteen", 2), ("MainBldg", 4)],
    "Canteen": [("Hostel", 2), ("Library", 3), ("Garden", 5)],
    "Library": [("Canteen", 3), ("ExamHall", 2), ("Garden", 2)],
    "MainBldg": [("Hostel", 4), ("Garden", 3)],
    "Garden": [("Canteen", 5), ("MainBldg", 3), ("Library", 2), ("ExamHall", 4)],
    "ExamHall": [("Library", 2), ("Garden", 4)]
}

def path_from(parent, goal):
    path = [goal]
    while path[-1] in parent:
        path.append(parent[path[-1]])
    return path[::-1]

def bfs(graph, start, goal):
    q, seen, parent, count = deque([start]), {start}, {}, 0
    while q:
        node = q.popleft()
        count += 1
        if node == goal:
            return path_from(parent, goal), count
        for nxt, _ in graph[node]:
            if nxt not in seen:
                seen.add(nxt); parent[nxt] = node; q.append(nxt)
    return None, count

def dfs(graph, start, goal):
    stack, seen, parent, count = [start], {start}, {}, 0
    while stack:
        node = stack.pop()
        count += 1
        if node == goal:
            return path_from(parent, goal), count
        for nxt, _ in graph[node]:
            if nxt not in seen:
                seen.add(nxt); parent[nxt] = node; stack.append(nxt)
    return None, count

def ucs(graph, start, goal):
    heap, best, parent, count = [(0, start)], {start: 0}, {}, 0
    while heap:
        cost, node = heapq.heappop(heap)
        if cost != best[node]:
            continue
        count += 1
        if node == goal:
            return path_from(parent, goal), cost, count
        for nxt, weight in graph[node]:
            new_cost = cost + weight
            if new_cost < best.get(nxt, float("inf")):
                best[nxt] = new_cost; parent[nxt] = node
                heapq.heappush(heap, (new_cost, nxt))
    return None, None, count

if __name__ == "__main__":
    s, g = "Hostel", "ExamHall"
    p, n = bfs(GRAPH, s, g)
    print("BFS:", " -> ".join(p), "| steps:", len(p)-1, "| expanded:", n)
    p, n = dfs(GRAPH, s, g)
    print("DFS:", " -> ".join(p), "| expanded:", n)
    p, cost, n = ucs(GRAPH, s, g)
    print("UCS:", " -> ".join(p), "| cost:", cost, "minutes | expanded:", n)
