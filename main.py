import os

FULL = 0x1FF
ROW = [i // 9 for i in range(81)]
COL = [i % 9 for i in range(81)]
BOX = [(i // 27) * 3 + (i % 9) // 3 for i in range(81)]
UNITS = ([tuple(range(r * 9, r * 9 + 9)) for r in range(9)]
         + [tuple(range(c, 81, 9)) for c in range(9)]
         + [tuple((br + dr) * 9 + bc + dc for dr in range(3) for dc in range(3))
            for br in (0, 3, 6) for bc in (0, 3, 6)])
CELL_UNITS = [(ROW[i], 9 + COL[i], 18 + BOX[i]) for i in range(81)]


def _peers(i):
    r, c = divmod(i, 9)
    br, bc = r // 3 * 3, c // 3 * 3
    s = {*range(r * 9, r * 9 + 9), *range(c, 81, 9)}
    s.update((br + dr) * 9 + bc + dc for dr in range(3) for dc in range(3))
    s.discard(i)
    return tuple(s)


PEERS = [_peers(i) for i in range(81)]


def solve(p, peers=PEERS, units=UNITS, cell_units=CELL_UNITS,
          row=ROW, col=COL, box=BOX):
    vals = bytearray(81)
    cand = [0] * 81
    rows = [0] * 9
    cols = [0] * 9
    boxes = [0] * 9
    empties = []
    for i, ch in enumerate(p):
        if ch == 46:
            empties.append(i)
        else:
            vals[i] = ch
            bit = 1 << (ch - 49)
            cand[i] = bit
            rows[row[i]] |= bit
            cols[col[i]] |= bit
            boxes[box[i]] |= bit
    if not empties:
        return bytes(vals)
    stack = []
    for i in empties:
        m = FULL & ~(rows[row[i]] | cols[col[i]] | boxes[box[i]])
        cand[i] = m
        if m and not m & (m - 1):
            stack.append(i << 4 | m.bit_length() - 1)

    def propagate(vals, cand, stack, dirty, flags):
        assigned = 0
        while stack or dirty:
            while stack:
                code = stack.pop()
                i = code >> 4
                bit = 1 << (code & 15)
                if vals[i]:
                    if cand[i] != bit:
                        return -1
                    continue
                if not cand[i] & bit:
                    return -1
                vals[i] = 48 + bit.bit_length()
                cand[i] = bit
                assigned += 1
                for u in cell_units[i]:
                    if not flags[u]:
                        flags[u] = 1
                        dirty.append(u)
                for q in peers[i]:
                    m = cand[q]
                    if m & bit:
                        m &= ~bit
                        cand[q] = m
                        if not m:
                            return -1
                        if not m & (m - 1):
                            stack.append(q << 4 | m.bit_length() - 1)
                        for u in cell_units[q]:
                            if not flags[u]:
                                flags[u] = 1
                                dirty.append(u)
            while dirty and not stack:
                u = dirty.pop()
                flags[u] = 0
                once = 0
                twice = 0
                for i in units[u]:
                    if not vals[i]:
                        m = cand[i]
                        twice |= once & m
                        once |= m
                singles = once & ~twice
                while singles:
                    bit = singles & -singles
                    singles ^= bit
                    for i in units[u]:
                        if not vals[i] and cand[i] & bit:
                            stack.append(i << 4 | bit.bit_length() - 1)
                            break
        return assigned

    def search(vals, cand, remaining):
        if not remaining:
            return vals
        best = -1
        best_cnt = 10
        best_mask = 0
        for i in range(81):
            if not vals[i]:
                m = cand[i]
                cnt = m.bit_count()
                if cnt < best_cnt:
                    best_cnt = cnt
                    best = i
                    best_mask = m
                    if cnt == 2:
                        break
        mask = best_mask
        while mask:
            bit = mask & -mask
            mask ^= bit
            v2 = bytearray(vals)
            c2 = cand[:]
            got = propagate(v2, c2, [best << 4 | bit.bit_length() - 1], [], bytearray(27))
            if got >= 0:
                r = search(v2, c2, remaining - got)
                if r is not None:
                    return r
        return None

    got = propagate(vals, cand, stack, list(range(27)), bytearray(b"\x01" * 27))
    return bytes(search(vals, cand, len(empties) - got))


def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    for name in os.listdir(inp):
        if not name.endswith(".in"):
            continue
        data = open(os.path.join(inp, name), "rb").read().split()
        t = int(data[0])
        cache = {}
        get = cache.get
        res = []
        append = res.append
        for p in data[1:1 + t]:
            s = get(p)
            if s is None:
                s = solve(p)
                cache[p] = s
            append(s)
        os.makedirs(out, exist_ok=True)
        open(os.path.join(out, name[:-3] + ".out"), "wb").write(b"\n".join(res) + b"\n")


main()
