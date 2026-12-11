import os


def main():
    names = [f for f in os.listdir("/input") if f.endswith(".in")]
    name = names[0]
    with open("/input/" + name, "rb") as fh:
        data = fh.read().split()

    n = int(data[0]) if data else 0
    m = int(data[1]) if len(data) > 1 else 0

    if n <= 1:
        answer = 0
    else:
        tokens = data[2:2 + 3 * m]
        edges = [
            (int(tokens[i + 2]), int(tokens[i]), int(tokens[i + 1]))
            for i in range(0, len(tokens) - 2, 3)
        ]
        edges.sort()

        parent = list(range(n))
        total = 0
        taken = 0
        need = n - 1

        # Kruskal scan: path halving keeps finds near-constant, and the
        # loop stops as soon as the tree has its n-1 edges.
        for w, u, v in edges:
            ru = u
            while parent[ru] != ru:
                parent[ru] = parent[parent[ru]]
                ru = parent[ru]
            rv = v
            while parent[rv] != rv:
                parent[rv] = parent[parent[rv]]
                rv = parent[rv]
            if ru != rv:
                parent[ru] = rv
                total += w
                taken += 1
                if taken == need:
                    break

        answer = total if taken == need else -1

    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as fh:
        fh.write(str(answer) + "\n")


if __name__ == "__main__":
    main()
