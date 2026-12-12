import sys
from collections import deque


class Dinic:
    def __init__(self, n):
        self.n = n
        self.graph = [[] for _ in range(n)]

    def add_edge(self, fr, to, cap):
        if cap <= 0:
            return
        self.graph[fr].append([to, len(self.graph[to]), cap])
        self.graph[to].append([fr, len(self.graph[fr]) - 1, 0])

    def bfs(self, s, t, level):
        for i in range(self.n):
            level[i] = -1
        level[s] = 0
        q = deque([s])
        while q:
            u = q.popleft()
            for v, _, cap in self.graph[u]:
                if cap > 0 and level[v] < 0:
                    level[v] = level[u] + 1
                    q.append(v)
        return level[t] >= 0

    def dfs(self, u, t, pushed, level, ptr):
        if pushed == 0 or u == t:
            return pushed
        for i in range(ptr[u], len(self.graph[u])):
            ptr[u] = i
            v, rev, cap = self.graph[u][i]
            if cap > 0 and level[v] == level[u] + 1:
                tr = self.dfs(v, t, min(pushed, cap), level, ptr)
                if tr > 0:
                    self.graph[u][i][2] -= tr
                    self.graph[v][rev][2] += tr
                    return tr
        return 0

    def max_flow(self, s, t):
        flow = 0
        level = [-1] * self.n
        inf = 10**9
        while self.bfs(s, t, level):
            ptr = [0] * self.n
            while True:
                pushed = self.dfs(s, t, inf, level, ptr)
                if pushed == 0:
                    break
                flow += pushed
        return flow


def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return

    it = iter(data)
    N = int(next(it))
    M = int(next(it))
    S = int(next(it))
    D = int(next(it))

    pop = [0] + [int(next(it)) for _ in range(N)]

    roads = []
    for _ in range(M):
        u = int(next(it))
        v = int(next(it))
        c = int(next(it))
        t = int(next(it))
        k = int(next(it))
        roads.append((u, v, c, t, k))

    centers = []
    for _ in range(D):
        z = int(next(it))
        cap = int(next(it))
        centers.append((z, cap))

    H = int(next(it))

    time_span = H + 1
    state_nodes = N * time_span
    SRC = state_nodes
    SINK = state_nodes + 1
    center_base = state_nodes + 2
    dinic = Dinic(center_base + D)

    inf = 10**9

    def nid(u, t):
        return (u - 1) * time_span + t

    for u in range(1, N + 1):
        if pop[u] > 0:
            dinic.add_edge(SRC, nid(u, 0), pop[u])

    for u in range(1, N + 1):
        for t in range(H):
            dinic.add_edge(nid(u, t), nid(u, t + 1), inf)

    for u, v, c, travel, close_t in roads:
        max_enter = min(close_t - 1, H - travel)
        for t in range(0, max_enter + 1):
            dinic.add_edge(nid(u, t), nid(v, t + travel), c)

    for idx, (z, cap) in enumerate(centers):
        c_node = center_base + idx
        for t in range(0, H + 1):
            dinic.add_edge(nid(z, t), c_node, inf)
        dinic.add_edge(c_node, SINK, cap)

    ans = dinic.max_flow(SRC, SINK)
    sys.stdout.write(str(ans))


if __name__ == "__main__":
    solve()
