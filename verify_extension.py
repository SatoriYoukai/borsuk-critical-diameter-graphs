"""Optional check for Sections 3 and 4. Python 3.10+, standard library.
Verify the finite graph and the integer Jacobian rank over F_101.
"""
from itertools import product, combinations


def require(ok, why):
    if not ok:
        raise ArithmeticError(why)


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mod_rank(rows, prime):
    basis = {}
    for raw in rows:
        row = [t % prime for t in raw]
        for k in range(len(row)):
            if row[k] == 0:
                continue
            if k in basis:
                a = row[k]
                row = [(u-a*v) % prime for u, v in zip(row, basis[k])]
            else:
                inv = pow(row[k], -1, prime)
                basis[k] = [(inv*u) % prime for u in row]
                break
    return len(basis)


def main():
    left = [x for x in product(range(-1, 2), repeat=4) if dot(x, x) == 2]
    omit = {(-2, 0, 0, 0), (1, -1, -1, -1)}
    right = [y for y in product(range(-2, 3), repeat=4)
             if dot(y, y) == 4 and y not in omit]
    n = len(left) + len(right)
    edges = []
    neighbors = [set() for _ in range(n)]
    jac = []
    for i, x in enumerate(left):
        for j, y in enumerate(right, start=len(left)):
            a = dot(x, y)
            require(a <= 2, "invalid incidence")
            if a != 2:
                continue
            edges.append((i, j))
            neighbors[i].add(j)
            neighbors[j].add(i)
            row = [0] * (4*n)
            row[4*i:4*i+4] = y
            row[4*j:4*j+4] = x
            jac.append(row)
    pinned = (left.index((-1, 1, 0, 0)),
              len(left) + right.index((-1, 1, 1, 1)))
    require(pinned in edges, "missing designated edge")
    sizes = len(left), len(right), len(edges)
    degrees = sorted(map(len, neighbors))
    overlap = max(len(x & y) for x, y in combinations(neighbors, 2))
    reached, todo = {0}, [0]
    while todo:
        new = neighbors[todo.pop()] - reached
        todo.extend(new)
        reached.update(new)
    rank = mod_rank(jac, 101)
    print("left right edges", *sizes)
    print("degree histogram", {d: degrees.count(d) for d in sorted(set(degrees))})
    print("max common neighbors", overlap)
    print("component of vertex 0", len(reached))
    print("Jacobian rows columns rank(mod 101)", len(jac), 4*n, rank)
    require(sizes == (24, 22, 132), "size")
    require(degrees == 12*[5] + 34*[6], "degrees")
    require(overlap == 3, "overlap")
    require(len(reached) == n, "disconnected")
    require(rank == len(jac), "row dependence")
    print("PASS")


if __name__ == "__main__":
    main()

