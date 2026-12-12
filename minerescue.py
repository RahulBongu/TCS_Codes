import sys
import heapq

def solve():
    tokens = sys.stdin.read().split()
    if not tokens:
        return

    idx = 0
    N = int(tokens[idx]); idx += 1
    M = int(tokens[idx]); idx += 1
    B = int(tokens[idx]); idx += 1
    K = int(tokens[idx]); idx += 1

    raw_tunnels = []
    for _ in range(M):
        u = int(tokens[idx]); idx += 1
        v = int(tokens[idx]); idx += 1
        t_cost = int(tokens[idx]); idx += 1
        o_cost = int(tokens[idx]); idx += 1
        raw_tunnels.append((u, v, t_cost, o_cost))

    worker_map = {}
    for w_i in range(K):
        w_chamber = int(tokens[idx]); idx += 1
        worker_map[w_chamber] = w_i

    R = int(tokens[idx]); idx += 1
    refill_stations = set()
    for _ in range(R):
        r_chamber = int(tokens[idx]); idx += 1
        refill_stations.add(r_chamber)

    C = int(tokens[idx]); idx += 1
    collapse_map = {}
    for c_i in range(C):
        cu = int(tokens[idx]); idx += 1
        cv = int(tokens[idx]); idx += 1
        edge_key = (min(cu, cv), max(cu, cv))
        collapse_map[edge_key] = c_i

    S = int(tokens[idx]); idx += 1
    D = int(tokens[idx]); idx += 1

    # Build adjacency list: u -> (v, time_cost, oxy_cost, collapse_idx)
    adj = [[] for _ in range(N + 1)]
    for u, v, t_cost, o_cost in raw_tunnels:
        edge_key = (min(u, v), max(u, v))
        c_idx = collapse_map.get(edge_key, -1)
        adj[u].append((v, t_cost, o_cost, c_idx))
        adj[v].append((u, t_cost, o_cost, c_idx))

    all_workers_mask = (1 << K) - 1
    start_wmask = 0
    if S in worker_map:
        start_wmask |= (1 << worker_map[S])

    # Pack state into a single integer: ((chamber * (B + 1) + oxy) << (K + C)) | (cmask << K) | wmask
    shift_bits = K + C
    dist = {}

    start_state = ((S * (B + 1) + B) << shift_bits) | start_wmask
    dist[start_state] = 0
    pq = [(0, S, B, start_wmask, 0)]

    while pq:
        time, u, oxy, wmask, cmask = heapq.heappop(pq)

        if u == D and wmask == all_workers_mask:
            sys.stdout.write(str(time))
            return

        cur_state = ((u * (B + 1) + oxy) << shift_bits) | (cmask << K) | wmask
        if time > dist.get(cur_state, 10**18):
            continue

        for v, t_cost, o_cost, c_idx in adj[u]:
            # Skip if collapsible tunnel has already collapsed
            if c_idx != -1 and ((cmask >> c_idx) & 1):
                continue

            # Skip if insufficient oxygen
            if oxy < o_cost:
                continue

            new_oxy = oxy - o_cost
            if v in refill_stations:
                new_oxy = B

            new_wmask = wmask
            if v in worker_map:
                new_wmask |= (1 << worker_map[v])

            new_cmask = cmask
            if c_idx != -1:
                new_cmask |= (1 << c_idx)

            new_time = time + t_cost
            nxt_state = ((v * (B + 1) + new_oxy) << shift_bits) | (new_cmask << K) | new_wmask

            if new_time < dist.get(nxt_state, 10**18):
                dist[nxt_state] = new_time
                heapq.heappush(pq, (new_time, v, new_oxy, new_wmask, new_cmask))

    sys.stdout.write("-1")

if __name__ == "__main__":
    solve()
    