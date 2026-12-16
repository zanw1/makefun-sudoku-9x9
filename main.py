import os

# 324 constraints x 10-bit slots: cell / row-digit / col-digit / box-digit.
# Slot low 9 bits = remaining options, bit 9 = constraint still active.
# Inactive slots are exactly 0, so x == 0 means every constraint is met.
# One 3240-bit int is the whole search state; committing an assignment is
# a single AND with its precomputed KEEP mask.
ALL = (1 << 3240) - 1
L = ALL // 1023
H = L << 9
KEEP = [0] * 729
POS2A = [-1] * 3240
AINFO = [None] * 729


def _build():
    union = [1 << (10 * s + 9) for s in range(324)]
    slots_of = [None] * 729
    pos2a = POS2A
    ainfo = AINFO
    for i in range(81):
        r, c = divmod(i, 9)
        b = (r // 3) * 3 + c // 3
        p = (r % 3) * 3 + c % 3
        for d in range(9):
            a = i * 9 + d
            ainfo[a] = (i, 49 + d)
            s1, s2 = i, 81 + r * 9 + d
            s3, s4 = 162 + c * 9 + d, 243 + b * 9 + d
            slots_of[a] = (s1, s2, s3, s4)
            m = ((1 << (10 * s1 + d)) | (1 << (10 * s2 + c))
                 | (1 << (10 * s3 + r)) | (1 << (10 * s4 + p)))
            pos2a[10 * s1 + d] = a
            pos2a[10 * s2 + c] = a
            pos2a[10 * s3 + r] = a
            pos2a[10 * s4 + p] = a
            union[s1] |= m
            union[s2] |= m
            union[s3] |= m
            union[s4] |= m
    keep = KEEP
    allx = ALL
    for a in range(729):
        s1, s2, s3, s4 = slots_of[a]
        keep[a] = allx ^ (union[s1] | union[s2] | union[s3] | union[s4])


_build()


def _search(x, ans, keep=KEEP, pos2a=POS2A, ainfo=AINFO,
            low=L, high=H):
    while True:
        if not x:
            return ans
        d1 = (x | high) - low
        if (x ^ d1) & high:
            return None
        y = x & d1
        d2 = (y | high) - low
        singles = (x ^ d2) & high
        if not singles:
            break
        # option bits of single-option slots; applying an assignment also
        # filters this set, dropping duplicates and conflicting forcings
        # (a dropped conflicting forcing leaves its slot with zero options,
        # which the next round detects)
        m = x & (singles - (singles >> 9))
        while m:
            a = pos2a[m.bit_length() - 1]
            i, ch = ainfo[a]
            ans[i] = ch
            k = keep[a]
            x &= k
            m &= k
    # MRV: keep peeling lowest options until some slot is emptied;
    # that slot had the fewest options (>=2, since no singles remain)
    cur = y
    while True:
        nxt = cur & ((cur | high) - low)
        dn = (nxt | high) - low
        found = (x ^ dn) & high
        if found:
            break
        cur = nxt
    slot = ((found & -found).bit_length() - 10) // 10
    cand = (x >> (10 * slot)) & 511
    base = 10 * slot
    while cand:
        lsb = cand & -cand
        cand ^= lsb
        a = pos2a[base + lsb.bit_length() - 1]
        ans2 = ans if not cand else bytearray(ans)
        i, ch = ainfo[a]
        ans2[i] = ch
        r = _search(x & keep[a], ans2)
        if r is not None:
            return r
    return None


def solve(p, keep=KEEP, allx=ALL):
    if p.count(46) == 0:
        return p
    x = allx
    for i, ch in enumerate(p):
        if ch != 46:
            x &= keep[i * 9 + ch - 49]
    return bytes(_search(x, bytearray(p)))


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
