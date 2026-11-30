# Practical 10: Value iteration for decision-making in a small grid world.
# Deterministic transitions; terminal states are +1 (goal) and -1 (pit).

ROWS, COLS = 3, 3
START = (2, 0)
GOAL = (0, 2)
PIT = (1, 2)
ACTIONS = {"U": (-1, 0), "D": (1, 0), "L": (0, -1), "R": (0, 1)}
GAMMA = 0.9
STEP_REWARD = -0.04

def move(state, action):
    dr, dc = ACTIONS[action]
    nr, nc = state[0] + dr, state[1] + dc
    if not (0 <= nr < ROWS and 0 <= nc < COLS):
        return state
    return (nr, nc)

def value_iteration():
    states = [(r, c) for r in range(ROWS) for c in range(COLS)
              if (r, c) not in (GOAL, PIT)]
    values = {state: 0.0 for state in states}
    values[GOAL], values[PIT] = 1.0, -1.0
    policy = {}

    for _ in range(100):
        delta = 0.0
        updated = dict(values)
        for state in states:
            choices = {}
            for action in ACTIONS:
                nxt = move(state, action)
                reward = 1.0 if nxt == GOAL else (-1.0 if nxt == PIT else STEP_REWARD)
                choices[action] = reward + GAMMA * values[nxt]
            best_action = max(choices, key=choices.get)
            updated[state] = choices[best_action]
            policy[state] = best_action
            delta = max(delta, abs(updated[state] - values[state]))
        values = updated
        if delta < 1e-8:
            break
    return values, policy

if __name__ == "__main__":
    values, policy = value_iteration()
    print("Grid world policy (G=goal, P=pit):")
    for r in range(ROWS):
        row = []
        for c in range(COLS):
            s = (r, c)
            row.append(" G " if s == GOAL else " P " if s == PIT
                       else f" {policy[s]} ")
        print("".join(row))
    print("\\nState values:")
    for r in range(ROWS):
        print(" ".join(f"{values.get((r,c), 1.0 if (r,c)==GOAL else -1.0):6.2f}"
                       for c in range(COLS)))
