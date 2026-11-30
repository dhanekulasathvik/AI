# Practical 9: STRIPS-style goal-stack planning for the Blocks World.
# State is represented by predicates: on(block, support), clear(block), ontable(block).

from collections import deque

INITIAL = (("A", "TABLE"), ("B", "A"), ("C", "TABLE"))
GOAL = (("A", "B"), ("B", "TABLE"), ("C", "TABLE"))

def state_to_dict(state):
    return dict(state)

def is_clear(block, state):
    return all(support != block for _, support in state)

def successors(state):
    positions = state_to_dict(state)
    blocks = list(positions)
    result = []
    for block in blocks:
        if not is_clear(block, state):
            continue
        old_support = positions[block]
        if old_support == "TABLE":
            continue
        # Move a clear block from its current support to the table.
        new = dict(positions)
        new[block] = "TABLE"
        result.append((tuple(sorted(new.items())), f"Move {block} from {old_support} to TABLE"))
        # Move a clear block onto another clear block.
        for target in blocks:
            if target != block and is_clear(target, state):
                new = dict(positions)
                new[block] = target
                result.append((tuple(sorted(new.items())), f"Move {block} from {old_support} onto {target}"))
    # Also move a clear block from table onto another clear block.
    for block in blocks:
        if positions[block] == "TABLE" and is_clear(block, state):
            for target in blocks:
                if target != block and is_clear(target, state):
                    new = dict(positions)
                    new[block] = target
                    result.append((tuple(sorted(new.items())), f"Move {block} from TABLE onto {target}"))
    return result

def plan(initial, goal):
    goal = tuple(sorted(goal))
    queue = deque([initial])
    parent = {initial: None}
    action_used = {}
    while queue:
        state = queue.popleft()
        if tuple(sorted(state)) == goal:
            actions = []
            while parent[state] is not None:
                actions.append(action_used[state])
                state = parent[state]
            return actions[::-1]
        for nxt, action in successors(state):
            if nxt not in parent:
                parent[nxt] = state
                action_used[nxt] = action
                queue.append(nxt)
    return None

if __name__ == "__main__":
    print("Initial state:", INITIAL)
    print("Goal state:", GOAL)
    actions = plan(INITIAL, GOAL)
    print("Plan:")
    if actions:
        for step, action in enumerate(actions, 1):
            print(f"{step}. {action}")
    else:
        print("No plan found.")
