import os

def lcs_length(a, b):
    """Bit-parallel LCS (Allison-Dix/Crochemore). Loop over the shorter
    string; masks are built from the longer one. Python ints serve as
    arbitrary-width bitvectors."""
    if a == b:
        return len(a)
    if len(a) < len(b):
        a, b = b, a  # a = longer (mask source), b = shorter (loop)
    if not b:
        return 0
    it = iter(a)
    if all(ch in it for ch in b):
        return len(b)
    masks = [0] * 256
    for i, ch in enumerate(a):
        masks[ch] |= (1 << i)
    if not any(masks[ch] for ch in b):
        return 0
    # state bitvector: bit i set <=> LCS state for prefix of a
    s = 0
    for ch in b:
        # Allison-Dix bit-parallel recurrence
        u = s | masks[ch]
        s = (s << 1) | 1
        s = u & ~(u - s)
    return s.bit_count()

def main():
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = None
    for fn in os.listdir(in_dir):
        if fn.endswith('.in'):
            name = fn
            break
    if name is None:
        return
    with open(os.path.join(in_dir, name), 'rb') as f:
        lines = f.read().split(b'\n')
    n = int(lines[0])
    out = []
    for i in range(n):
        a = lines[1 + 2 * i]
        b = lines[2 + 2 * i]
        out.append(str(lcs_length(a, b)))
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, name[:-3] + '.out'), 'w') as f:
        f.write('\n'.join(out) + '\n')

if __name__ == '__main__':
    main()
