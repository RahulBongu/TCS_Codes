import sys

def solve():
    lines = [line.strip() for line in sys.stdin.read().splitlines() if line.strip()]
    if not lines:
        return

    n = int(lines[0])
    # Each element on tape is a tuple: (char, is_visible, is_locked)
    tape = []
    history = []

    def find_rightmost_unprotected(current_tape):
        for i in range(len(current_tape) - 1, -1, -1):
            ch, vis, locked = current_tape[i]
            if ch == '#':
                break
            if vis and not locked:
                return i
        return -1

    def find_rightmost_visible(current_tape):
        for i in range(len(current_tape) - 1, -1, -1):
            ch, vis, _ = current_tape[i]
            if ch == '#':
                break
            if vis:
                return i
        return -1

    for i in range(1, n + 1):
        cmd = lines[i]

        if cmd.startswith("PRINT "):
            c = cmd.split(" ", 1)[1]
            prev_tape = list(tape)

            if 'a' <= c <= 'z':
                tape.append((c, True, False))
                history.append(prev_tape)

            elif 'A' <= c <= 'Z':
                idx = find_rightmost_unprotected(tape)
                if idx != -1:
                    tape.pop(idx)
                tape.append((c, True, False))
                history.append(prev_tape)

            elif c == '#':
                tape.append(('#', False, False))
                history.append(prev_tape)

            elif c == '~':
                idx = find_rightmost_unprotected(tape)
                if idx != -1:
                    tape.pop(idx)
                    history.append(prev_tape)

        elif cmd == "BACKSPACE":
            idx = find_rightmost_unprotected(tape)
            if idx != -1:
                history.append(list(tape))
                tape.pop(idx)

        elif cmd == "LOCK":
            idx = find_rightmost_visible(tape)
            if idx != -1:
                history.append(list(tape))
                ch, vis, locked = tape[idx]
                tape[idx] = (ch, vis, not locked)

        elif cmd.startswith("ERASE "):
            k = int(cmd.split(" ", 1)[1])
            if k > 0:
                to_delete = []
                for idx in range(len(tape) - 1, -1, -1):
                    ch, vis, locked = tape[idx]
                    if ch == '#':
                        break
                    if vis and not locked:
                        to_delete.append(idx)
                        if len(to_delete) == k:
                            break
                if to_delete:
                    history.append(list(tape))
                    for idx in to_delete:
                        tape.pop(idx)

        elif cmd == "UNDO":
            if history:
                tape = history.pop()

    result = "".join(ch for ch, vis, _ in tape if vis)
    sys.stdout.write(result if result else "EMPTY")

if __name__ == "__main__":
    solve()
