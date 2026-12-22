import sys
p=sys.argv[1]; s=open(p,encoding="utf-8").read()
s=s.replace('''    def __init__(self, lo, hi, h):
        self.lo = np.array(lo, float)''','''    def __init__(self, lo, hi, h, minpad=1.0, shift=(0, 0, 0)):
        """minpad: every shape is evaluated this far round its box (at least the largest blend radius used
        later), so a later smooth join never meets the edge of an earlier shape's block.
        shift: moves every shape added (studs)."""
        self.minpad = minpad
        self.shift = np.array(shift, float)
        self.lo = np.array(lo, float)''')
s=s.replace('''        lo, hi = shape.bbox()
        i0''','''        lo, hi = shape.bbox()
        lo = lo + self.shift; hi = hi + self.shift
        pad = max(pad, self.minpad)
        i0''')
s=s.replace('''        P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1)
        return sl, P, X.shape''','''        P = np.stack([X.ravel(), Y.ravel(), Z.ravel()], axis=1) - self.shift
        return sl, P, X.shape''')
open(p,"w",encoding="utf-8").write(s)
print("ok", s.count("self.shift"))
