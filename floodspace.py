import heapq
import sys


def solve():
    lines = [
        line.strip()
        for line in sys.stdin.read().splitlines()
        if line.strip()
    ]

    if not lines:
        return

    N, M, B = map(int, lines[0].split()[:3])

    grid = []
    start_r = start_c = -1

    for r in range(N):
        line = lines[r + 1]
        parts = line.split()

        if len(parts) == M:
            row = parts
        else:
            row = list(line.replace(" ", ""))

        if len(row) != M:
            sys.stdout.write("-1")
            return

        grid.append(row)

        for c in range(M):
            if row[c] == 'S':
                start_r, start_c = r, c

    if start_r == -1:
        sys.stdout.write("-1")
        return

    # State: (time, row, column, oxygen, collected switches)
    pq = [(0, start_r, start_c, B, "")]
    visited = set()

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while pq:
        time, r, c, oxy, switches = heapq.heappop(pq)

        state = (r, c, oxy, switches)

        if state in visited:
            continue

        visited.add(state)

        if grid[r][c] == 'X':
            sys.stdout.write(str(time))
            return

        for dr, dc in directions:
            nr = r + dr
            nc = c + dc

            if not (0 <= nr < N and 0 <= nc < M):
                continue

            cell = grid[nr][nc]

            if cell == '#':
                continue

            # Gates A-E require their corresponding switches a-e.
            if 'A' <= cell <= 'E' and cell.lower() not in switches:
                continue

            new_oxy = oxy
            new_switches = switches
            cost = 1

            if cell == 'M':
                cost = 3

            elif cell == 'F':
                if oxy <= 0:
                    continue

                cost = 2
                new_oxy -= 1

            elif cell in ('O', 'D'):
                new_oxy = B

            elif 'a' <= cell <= 'e':
                if cell not in switches:
                    new_switches = ''.join(sorted(switches + cell))

            new_state = (nr, nc, new_oxy, new_switches)

            if new_state not in visited:
                heapq.heappush(
                    pq,
                    (
                        time + cost,
                        nr,
                        nc,
                        new_oxy,
                        new_switches
                    )
                )

    sys.stdout.write("-1")


if __name__ == "__main__":
    solve()