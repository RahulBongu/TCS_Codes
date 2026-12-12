import heapq
import sys


def solve():
    data = sys.stdin.read().strip().split()
    if not data:
        return

    it = iter(data)
    N = int(next(it))
    M = int(next(it))
    S = int(next(it))
    D = int(next(it))
    E = int(next(it))
    K = int(next(it))
    P = int(next(it))

    if S == D:
        sys.stdout.write("0")
        return

    adj = [[] for _ in range(N + 1)]
    for idx in range(M):
        u = int(next(it))
        v = int(next(it))
        c = int(next(it))
        r = int(next(it))
        adj[u].append((v, idx, c, r))
        adj[v].append((u, idx, c, r))

    room_keys = [0] * (N + 1)
    for k_idx in range(K):
        key_room = int(next(it))
        room_keys[key_room] |= 1 << k_idx

    room_switches = [[] for _ in range(N + 1)]
    sw_unlock_mask = [0] * P
    sw_disable_mask = [0] * P

    for s_idx in range(P):
        sw_room = int(next(it))
        room_switches[sw_room].append(s_idx)

        l_cnt = int(next(it))
        for _ in range(l_cnt):
            door_num = int(next(it))
            sw_unlock_mask[s_idx] |= 1 << (door_num - 1)

        b_cnt = int(next(it))
        for _ in range(b_cnt):
            door_num = int(next(it))
            sw_disable_mask[s_idx] |= 1 << (door_num - 1)

    def enter_room(room, keys_mask, sw_mask, unlocked_mask, disabled_mask):
        keys_mask |= room_keys[room]
        for s_idx in room_switches[room]:
            if not (sw_mask & (1 << s_idx)):
                sw_mask |= 1 << s_idx
                unlocked_mask |= sw_unlock_mask[s_idx]
                disabled_mask |= sw_disable_mask[s_idx]
        return keys_mask, sw_mask, unlocked_mask, disabled_mask

    init_keys, init_sw, init_un, init_dis = enter_room(S, 0, 0, 0, 0)

    inf = 10**9
    dist = {}
    start_state = (S, init_keys, init_sw, init_un, init_dis)
    dist[start_state] = 0
    pq = [(0, S, init_keys, init_sw, init_un, init_dis)]

    while pq:
        cur_cost, u, k_mask, s_mask, un_mask, dis_mask = heapq.heappop(pq)
        state = (u, k_mask, s_mask, un_mask, dis_mask)
        if cur_cost > dist.get(state, inf):
            continue
        if u == D:
            sys.stdout.write(str(cur_cost))
            return

        for v, d_idx, c, req_k in adj[u]:
            if cur_cost + c > E:
                continue
            d_bit = 1 << d_idx
            if dis_mask & d_bit:
                continue

            next_k = k_mask
            next_un = un_mask

            if req_k == 0 or (un_mask & d_bit):
                pass
            else:
                k_bit = 1 << (req_k - 1)
                if k_mask & k_bit:
                    next_k = k_mask & ~k_bit
                    next_un = un_mask | d_bit
                else:
                    continue

            nk, ns, nun, ndis = enter_room(v, next_k, s_mask, next_un, dis_mask)
            n_cost = cur_cost + c
            n_state = (v, nk, ns, nun, ndis)
            if n_cost < dist.get(n_state, inf):
                dist[n_state] = n_cost
                heapq.heappush(pq, (n_cost, v, nk, ns, nun, ndis))

    sys.stdout.write("-1")


if __name__ == "__main__":
    solve()
