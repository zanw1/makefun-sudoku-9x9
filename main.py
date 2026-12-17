import os  # 3240-bit exact-cover sudoku; flipped active bits expose singles
ALL = (1 << 3240) - 1
L = ALL // 1023
H = L << 9
J = H - L
def _build():
    p10 = ((1 << 90) - 1) // 1023
    g = [0] * 27
    gg = [0] * 81
    for i in range(81):
        r, c = divmod(i, 9)
        b = r // 3 * 3 + c // 3
        u = (1 << (810 + 90 * r + c)) | (1 << (1620 + 90 * c + r)) \
            | (1 << (2430 + 90 * b + r % 3 * 3 + c % 3))
        gg[i] = u
        m = (1 << (10 * i)) | u
        g[r] |= m
        g[9 + c] |= m
        g[18 + b] |= m
    for r in range(9):
        g[r] |= 1 << (819 + 90 * r)
        g[9 + r] |= 1 << (1629 + 90 * r)
        g[18 + r] |= 1 << (2439 + 90 * r)
    low = (1 << 810) - 1
    keep = []
    rec = [None] * 3241
    for i in range(81):
        r, c = divmod(i, 9)
        b = r // 3 * 3 + c // 3
        m = g[r] | g[9 + c] | g[18 + b]
        p = m & low
        q = (m ^ p) ^ gg[i]
        p ^= 1 << (10 * i)
        basek = ALL ^ ((1023 << (10 * i)) | (gg[i] * p10))
        t = []
        for d in range(9):
            k = basek ^ p ^ q
            keep.append(k)
            t.append((i, 49 + d, k))
            p <<= 1
            q <<= 10
        rec[10 * i + 1:10 * i + 10] = t
        for s in (811 + 90 * r + c, 1621 + 90 * c + r,
                  2431 + 90 * b + r % 3 * 3 + c % 3):
            rec[s:s + 81:10] = t
    return keep, rec
KEEP, REC = _build()
def _search(x, ans, known=True, rec=REC, low=L, high=H, j=J):
    while True:
        while True:
            if not x:
                return ans
            d = (x ^ high) - low
            if not known and d & high:
                return None
            y = x & d
            e = y + j
            singles = (x ^ e) & high
            if not singles:
                break
            m = x & (singles - (singles >> 9))
            while m:
                i, ch, k = rec[m.bit_length()]
                ans[i] = ch
                x &= k
                m &= k
        cur = y
        dn = e - low
        while True:
            cur &= dn
            dn = cur + j
            found = (x ^ dn) & high
            if found:
                break
        base = (found & -found).bit_length() - 10
        cand = (x >> base) & 511
        while cand:
            lsb = cand & -cand
            cand ^= lsb
            i, ch, k = rec[base + lsb.bit_length()]
            ans[i] = ch
            if not cand:
                x &= k
                break
            r = _search(x & k, ans, False)
            if r is not None:
                return r
def solve(p, keep=KEEP, allx=ALL):
    if 46 not in p:
        return p
    x = allx
    for ch, b in zip(p, range(-49, 680, 9)):
        if ch != 46:
            x &= keep[b + ch]
    return bytes(_search(x, bytearray(p)))
def main():
    inp = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    for name in os.listdir(inp):
        if not name.endswith(".in"):
            continue
        data = open(os.path.join(inp, name), "rb").read().split()
        cache = {}
        get = cache.get
        res = []
        append = res.append
        for p in data[1:1 + int(data[0])]:
            s = get(p)
            if s is None:
                s = solve(p)
                cache[p] = s
            append(s)
        open(os.path.join(out, name[:-3] + ".out"), "wb").write(
            b"\n".join(res) + b"\n")
main()
