# Practical 6: Constraint Satisfaction Problem (CSP).
# Demonstrates map colouring and the N-Queens constraint problem.

REGIONS = ["A", "B", "C", "D", "E"]
NEIGHBOURS = {
    "A": ["B", "C"],
    "B": ["A", "C", "D"],
    "C": ["A", "B", "D", "E"],
    "D": ["B", "C", "E"],
    "E": ["C", "D"]
}
COLOURS = ["Red", "Green", "Blue"]

def map_colouring():
    assignment = {}
    def backtrack():
        if len(assignment) == len(REGIONS):
            return True
        region = next(r for r in REGIONS if r not in assignment)
        for colour in COLOURS:
            if all(assignment.get(n) != colour for n in NEIGHBOURS[region]):
                assignment[region] = colour
                if backtrack():
                    return True
                del assignment[region]
        return False
    return backtrack(), assignment

def solve_n_queens(n=8):
    columns = []
    def safe(row, col):
        for old_row, old_col in enumerate(columns):
            if old_col == col or abs(old_row-row) == abs(old_col-col):
                return False
        return True
    def backtrack(row):
        if row == n:
            return True
        for col in range(n):
            if safe(row, col):
                columns.append(col)
                if backtrack(row + 1):
                    return True
                columns.pop()
        return False
    return columns if backtrack(0) else None

if __name__ == "__main__":
    ok, assignment = map_colouring()
    print("MAP COLOURING")
    for region in REGIONS:
        print(f"Region {region}: {assignment[region]}")
    print("Valid colouring:", ok)

    solution = solve_n_queens(8)
    print("\\n8-QUEENS SOLUTION (column for each row):", solution)
    for row in range(8):
        print(" ".join("Q" if solution[row] == col else "." for col in range(8)))
