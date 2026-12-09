import sys
from collections import deque

def solve_one(grid, R, C, s, e):
    # grid: bytes flat length R*C, 35='#', others open
    # BFS from s, early exit at e
    if s == e:
        return 0
    N = R * C
    dist = [-1] * N
    dist[s] = 0
    dq = deque()
    dq.append(s)
    # local refs for speed
    g = grid
    while dq:
        cur = dq.popleft()
        d = dist[cur] + 1
        r, c = divmod(cur, C)
        # up
        if r > 0:
            nb = cur - C
            if dist[nb] == -1 and g[nb] != 35:
                if nb == e:
                    return d
                dist[nb] = d
                dq.append(nb)
        # down
        if r + 1 < R:
            nb = cur + C
            if dist[nb] == -1 and g[nb] != 35:
                if nb == e:
                    return d
                dist[nb] = d
                dq.append(nb)
        # left
        if c > 0:
            nb = cur - 1
            if dist[nb] == -1 and g[nb] != 35:
                if nb == e:
                    return d
                dist[nb] = d
                dq.append(nb)
        # right
        if c + 1 < C:
            nb = cur + 1
            if dist[nb] == -1 and g[nb] != 35:
                if nb == e:
                    return d
                dist[nb] = d
                dq.append(nb)
    return -1

def main():
    import os
    # If /input/*.in exists (Docker harness mode), process files to /output
    if os.path.isdir('/input'):
        try:
            names = sorted([f for f in os.listdir('/input') if f.endswith('.in')])
        except OSError:
            names = []
        if names:
            os.makedirs('/output', exist_ok=True)
            for name in names:
                with open(os.path.join('/input', name), 'rb') as f:
                    data = f.read().split()
                # data format same as stdin mode, but file may be single batch?
                # Reuse stdin parser by feeding data tokens
                out_lines = parse_and_solve(data)
                base = name[:-3]  # strip .in
                with open(os.path.join('/output', base + '.out'), 'w') as out:
                    out.write('\n'.join(out_lines) + ('\n' if out_lines else ''))
            return
    data = sys.stdin.buffer.read().split()
    out_lines = parse_and_solve(data)
    sys.stdout.write('\n'.join(out_lines))
    if out_lines:
        sys.stdout.write('\n')

def parse_and_solve(data):
    if not data:
        return []
    it = iter(data)
    try:
        t = int(next(it))
    except StopIteration:
        return []
    out = []
    for _ in range(t):
        try:
            R = int(next(it)); C = int(next(it))
        except StopIteration:
            break
        rows = []
        s = -1; e = -1
        for r in range(R):
            try:
                row = next(it)
            except StopIteration:
                row = b''
            # row may be bytes; ensure length C (if split broke it, pad)
            rows.append(row)
            # find S/E in this row
            idx_s = row.find(b'S')
            if idx_s != -1:
                s = r * C + idx_s
            idx_e = row.find(b'E')
            if idx_e != -1:
                e = r * C + idx_e
        grid = b''.join(rows)
        # safety: if grid shorter, pad with walls
        if len(grid) < R * C:
            grid = grid + b'#' * (R * C - len(grid))
        if s == -1 or e == -1:
            out.append('-1')
        else:
            out.append(str(solve_one(grid, R, C, s, e)))
    return out

if __name__ == '__main__':
    main()
