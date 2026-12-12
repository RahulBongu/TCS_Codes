import re
import sys

def parse_polygon_cells(instr_str):
    tokens = re.findall(r'([NSEW])(\d+)', instr_str.strip())
    x, y = 0, 0
    vert_edges = []

    for direction, dist_s in tokens:
        dist = int(dist_s)
        nx, ny = x, y
        if direction == 'N':
            ny += dist
            vert_edges.append((x, y, ny))
        elif direction == 'S':
            ny -= dist
            vert_edges.append((x, ny, y))
        elif direction == 'E':
            nx += dist
        elif direction == 'W':
            nx -= dist
        x, y = nx, ny

    min_x = min(e[0] for e in vert_edges)
    max_x = max(e[0] for e in vert_edges)
    min_y = min(e[1] for e in vert_edges)
    max_y = max(e[2] for e in vert_edges)

    cells = set()
    for cy in range(min_y, max_y):
        xs = sorted(vx for vx, y1, y2 in vert_edges if y1 <= cy < y2)
        for i in range(0, len(xs), 2):
            for cx in range(xs[i], xs[i + 1]):
                cells.add((cx - min_x, cy - min_y))

    return cells

def get_rotations(base_cells, H, W):
    seen = set()
    orientations = []
    curr = list(base_cells)

    for _ in range(4):
        min_x = min(x for x, _ in curr)
        min_y = min(y for _, y in curr)
        norm = sorted((x - min_x, y - min_y) for x, y in curr)
        key = tuple(norm)

        if key not in seen:
            seen.add(key)
            bw = max(x for x, _ in norm) + 1
            bh = max(y for _, y in norm) + 1
            if bw <= W and bh <= H:
                row_masks = [0] * bh
                for cx, cy in norm:
                    row_masks[cy] |= (1 << cx)
                placements = []
                for c in range(W - bw + 1):
                    shifted = tuple(m << c for m in row_masks)
                    placements.append((bh, shifted))
                orientations.append(placements)

        curr = [(y, -x) for x, y in curr]

    all_placements = []
    for plist in orientations:
        all_placements.extend(plist)
    return all_placements

def solve():
    tokens = sys.stdin.read().split()
    if len(tokens) < 3:
        return

    H = int(tokens[0])
    W = int(tokens[1])
    K = int(tokens[2])

    block_placements = []
    for i in range(K):
        cells = parse_polygon_cells(tokens[3 + i])
        plist = get_rotations(cells, H, W)
        if not plist:
            sys.stdout.write("GAME OVER!")
            return
        block_placements.append(plist)

    best_height = H + 1
    visited = set()

    def dfs(idx, board, cur_h):
        nonlocal best_height
        if cur_h >= best_height:
            return
        if idx == K:
            best_height = cur_h
            return

        state = (idx, board)
        if state in visited:
            return
        visited.add(state)

        candidates = []
        for bh, shifted_masks in block_placements[idx]:
            start_r = H - bh
            valid_r = -1
            for r in range(start_r, -1, -1):
                collision = False
                for dy in range(bh):
                    if board[r + dy] & shifted_masks[dy]:
                        collision = True
                        break
                if collision:
                    break
                valid_r = r

            if valid_r != -1:
                new_h = max(cur_h, valid_r + bh)
                if new_h < best_height:
                    candidates.append((new_h, valid_r, bh, shifted_masks))

        candidates.sort(key=lambda x: x[0])

        board_list = list(board)
        for new_h, r, bh, shifted_masks in candidates:
            if new_h >= best_height:
                break
            for dy in range(bh):
                board_list[r + dy] |= shifted_masks[dy]
            dfs(idx + 1, tuple(board_list), new_h)
            for dy in range(bh):
                board_list[r + dy] ^= shifted_masks[dy]

    initial_board = tuple(0 for _ in range(H))
    dfs(0, initial_board, 0)

    if best_height <= H:
        sys.stdout.write(str(best_height))
    else:
        sys.stdout.write("GAME OVER!")

if __name__ == "__main__":
    solve()