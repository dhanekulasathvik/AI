# Practical 1: Simple Reflex Agent (Cleaning Robot)
def sense(room, pos):
    return room[pos]

def reflex_agent(percept):
    return "Suck" if percept == "Dirty" else "Move"

def run():
    room = ["Dirty", "Clean", "Dirty", "Clean", "Dirty"]
    print("Starting room:", room)
    for pos in range(len(room)):
        percept = sense(room, pos)
        action = reflex_agent(percept)
        if action == "Suck":
            room[pos] = "Clean"
        print("Tile", pos, "|", percept, "->", action, "->", room[pos])
    print("Final room:", room)
    print("Goal reached?", all(tile == "Clean" for tile in room))

if __name__ == "__main__":
    run()
