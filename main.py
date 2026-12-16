import os

# 3240-bit exact-cover state; KEEP from digit-shifted unit templates.
ALL = (1 << 3240) - 1
L = ALL // 1023
H = L << 9


def _build():
    p10 = ((1 << 90) - 1) // 1023
    grow = [0] * 9
    gcol = [0] * 9
    gbox = [0] * 9
    gg = [0] * 81
    for i in range(81):
        r, c = divmod(i, 9)
        b = (r // 3) * 3 + c // 3
        p = (r % 3) * 3 + c % 3
        g = (1 << (810 + 90 * r + c)) | (1 << (1620 + 90 * c + r)) \
            | (1 << (2430 + 90 * b + p))
        gg[i] = g
        m = (1 << (10 * i)) | g
        grow[r] |= m
        gcol[c] |= m
        gbox[b] |= m
    for r in range(9):
        grow[r] |= 1 << (819 + 90 * r)
        gcol[r] |= 1 << (1629 + 90 * r)
        gbox[r] |= 1 << (2439 + 90 * r)
    low = (1 << 810) - 1
    keep = []
    for i in range(81):
        r, c = divmod(i, 9)
        m = grow[r] | gcol[c] | gbox[(r // 3) * 3 + c // 3]
        p = m & low
        q = m ^ p
        cc = (1023 << (10 * i)) | (gg[i] * p10)
        for d in range(9):
            keep.append(ALL ^ (cc | p | q))
            p <<= 1
            q <<= 10
    recs = [(i, 49 + d, keep[i * 9 + d]) for i in range(81) for d in range(9)]
    rec = [None] * 3241
    for i in range(81):
        rec[10 * i + 1:10 * i + 10] = recs[i * 9:i * 9 + 9]
    for r in range(9):
        for d in range(9):
            rec[811 + 90 * r + 10 * d:820 + 90 * r + 10 * d] = \
                recs[81 * r + d:81 * r + d + 81:9]
            rec[1621 + 90 * r + 10 * d:1630 + 90 * r + 10 * d] = \
                recs[9 * r + d:729:81]
    for b in range(9):
        br, bc = divmod(b, 3)
        for d in range(9):
            rec[2431 + 90 * b + 10 * d:2440 + 90 * b + 10 * d] = [
                recs[((br * 3 + pr) * 9 + bc * 3 + pc) * 9 + d]
                for pr in range(3) for pc in range(3)]
    return keep, rec


KEEP, REC = _build()


def _search(x, ans, rec=REC, low=L, high=H):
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
        m = x & (singles - (singles >> 9))
        while m:
            i, ch, k = rec[m.bit_length()]
            ans[i] = ch
            x &= k
            m &= k
    cur = y
    dn = d2
    while True:
        nxt = cur & dn
        dn = (nxt | high) - low
        found = (x ^ dn) & high
        if found:
            break
        cur = nxt
    base = (found & -found).bit_length() - 10
    cand = (x >> base) & 511
    while cand:
        lsb = cand & -cand
        cand ^= lsb
        i, ch, k = rec[base + lsb.bit_length()]
        ans2 = ans if not cand else bytearray(ans)
        ans2[i] = ch
        r = _search(x & k, ans2)
        if r is not None:
            return r
    return None


def solve(p, keep=KEEP, allx=ALL):
    if 46 not in p:
        return p
    x = allx
    for ch, b in zip(p, range(0, 729, 9)):
        if ch != 46:
            x &= keep[b + ch - 49]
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
        open(os.path.join(out, name[:-3] + ".out"), "wb").write(
            b"\n".join(res) + b"\n")


main()
