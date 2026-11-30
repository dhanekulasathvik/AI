# Practical 3: A* heuristic search for the 8-puzzle.
# Compare misplaced-tile and Manhattan-distance heuristics.
import heapq

START = (1, 2, 3,
         4, 0, 6,
         7, 5, 8)
GOAL = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)

def misplaced_tiles(state):
    return sum(1 for i, tile in enumerate(state)
               if tile != 0 and tile != GOAL[i])

def manhattan_distance(state):
    distance = 0
    for index, tile in enumerate(state):
        if tile == 0:
            continue
        goal_index = GOAL.index(tile)
        row, col = divmod(index, 3)
        goal_row, goal_col = divmod(goal_index, 3)
        distance += abs(row - goal_row) + abs(col - goal_col)
    return distance

def successors(state):
    zero = state.index(0)
    row, col = divmod(zero, 3)
    result = []
    for dr, dc in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        nr, nc = row + dr, col + dc
        if 0 <= nr < 3 and 0 <= nc < 3:
            new_zero = nr * 3 + nc
            board = list(state)
            board[zero], board[new_zero] = board[new_zero], board[zero]
            result.append(tuple(board))
    return result

def astar(start, heuristic):
    frontier = [(heuristic(start), 0, start)]
    best_g = {start: 0}
    parent = {}
    expanded = 0
    while frontier:
        _, g, state = heapq.heappop(frontier)
        if g != best_g.get(state):
            continue
        expanded += 1
        if state == GOAL:
            path = [state]
            while path[-1] in parent:
                path.append(parent[path[-1]])
            return path[::-1], g, expanded
        for nxt in successors(state):
            new_g = g + 1
            if new_g < best_g.get(nxt, float("inf")):
                best_g[nxt] = new_g
                parent[nxt] = state
                heapq.heappush(frontier, (new_g + heuristic(nxt), new_g, nxt))
    return None, None, expanded

def print_board(state):
    for i in range(0, 9, 3):
        print(" ".join("_" if x == 0 else str(x) for x in state[i:i+3]))

if __name__ == "__main__":
    print("Start state:")
    print_board(START)
    print("Goal state:")
    print_board(GOAL)
    for name, heuristic in (("Misplaced tiles", misplaced_tiles),
                            ("Manhattan distance", manhattan_distance)):
        path, moves, expanded = astar(START, heuristic)
        print(f"{name}: moves={moves}, nodes expanded={expanded}")
        print("Solution:")
        for state in path:
            print_board(state)
            print()
