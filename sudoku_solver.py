import os
from collections import deque

cells = [(i, j) for i in range(9) for j in range(9)]

adj = {}
for r in range(9):
    for c in range(9):
        s = set()

        for k in range(9):
            s.add((r, k))
            s.add((k, c))

        sr = (r // 3) * 3
        sc = (c // 3) * 3
        for i in range(3):
            for j in range(3):
                s.add((sr + i, sc + j))

        s.discard((r, c))
        adj[(r, c)] = s


def load(file):
    g = {}
    with open(file) as f:
        lines = [x.strip() for x in f]

    for r in range(9):
        for c in range(9):
            n = int(lines[r][c])
            if n == 0:
                g[(r, c)] = list(range(1, 10))
            else:
                g[(r, c)] = [n]
    return g


def show(sol):
    for r in range(9):
        for c in range(9):
            print(sol.get((r, c), 0), end=" ")
        print()
    print()


# AC-3 algorithm to make domains consistent
def ac3(g):
    q = deque([(x, y) for x in cells for y in adj[x]])

    while q:
        xi, xj = q.popleft()

        if revise(g, xi, xj):
            if len(g[xi]) == 0:
                return False
            for xk in adj[xi]:
                if xk != xj:
                    q.append((xk, xi))
    return True


# remove invalid values between two variables
def revise(g, xi, xj):
    change = False
    for v in g[xi][:]:
        if len(g[xj]) == 1 and g[xj][0] == v:
            g[xi].remove(v)
            change = True
    return change


# choose variable with minimum domain
def pick_var(assign, g):
    rem = [v for v in cells if v not in assign]
    return min(rem, key=lambda x: len(g[x]))


# forward checking after assigning value
def forward(g, var, val, assign):
    rem = []
    for n in adj[var]:
        if n not in assign and val in g[n]:
            g[n].remove(val)
            rem.append((n, val))
    return rem


def undo(g, rem):
    for v, val in rem:
        if val not in g[v]:
            g[v].append(val)


# backtracking search with forward checking
def solve(assign, g, st):
    st["calls"] += 1

    if len(assign) == 81:
        return assign

    var = pick_var(assign, g)

    for val in g[var]:
        if all(assign.get(n) != val for n in adj[var]):

            assign[var] = val
            rem = forward(g, var, val, assign)

            if all(len(g[n]) > 0 for n in adj[var]):
                res = solve(assign, g, st)
                if res:
                    return res

            del assign[var]
            undo(g, rem)

    st["fails"] += 1
    return None


def run(file):
    print("\nSolving:", file)

    g = load(file)
    st = {"calls": 0, "fails": 0}

    if not ac3(g):
        print("Invalid")
        return

    assign = {}
    for v in g:
        if len(g[v]) == 1:
            assign[v] = g[v][0]

    ans = solve(assign, g, st)

    if ans:
        show(ans)
        print("Calls:", st["calls"])
        print("Fails:", st["fails"])
    else:
        print("No solution")


if __name__ == "__main__":
    files = ["easy.txt", "medium.txt", "hard.txt", "expert.txt"]

    for f in files:
        if os.path.exists(f):
            run(f)
        else:
            print(f, "not found")
