# Things players use (2026-12-22): the ten cat boxes, the sailboat, the seven fishing rods, the bed sign, dock rails and cat toys.
# Boxes: front (paw) at -Y, body 3.4 x 3.4 x 2.8 with its bottom at z 0; all share one shape and gain trim, a topper and glow by rarity.
# Boat and rods point to +Y (Roblox -Z). Boat: water at z 0, helm at (1.65, -2.5, 1.15), cat cushion top at (0, -6.5, 2.21).
# Run: blender -b -t 3 --factory-startup -P gear.py -- [Names] --sheet
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from zone_c import *
import zone_c
P.update({k: hx(v) for k, v in dict(
    card="C98F5E", card_hi="EBBE8B", card_lo="96624A", mint="62C96C", mint_hi="B4F09A", mint_lo="2F8E5E", sky="4F9DF7", sky_hi="A9DAFF", sky_lo="3565C9", viol="A268F2", viol_hi="DDBEFF", viol_lo="6A3FC2",
    sun="FFC23A", sun_hi="FFEFA6", sun_lo="D9822F", ruby="EE4562", ruby_hi="FF9CA0", ruby_lo="A42458", cosmos="4C3AD0", cosmos_hi="9C8BFF", cosmos_lo="29207F", night="2C2742", night_hi="5D5480", night_lo="191529",
    teal="35CDBB", teal_hi="A8F8E2", teal_lo="1B8796", ivory="FFF6E2", ivory_hi="FFFFFF", ivory_lo="E2CBB4", bamboo="93C661", bamboo_hi="D8F09A", bamboo_lo="5C9150", coralr="FF7F72", coralr_hi="FFC2AE", coralr_lo="CC4B6A", navy="38489C", navy_hi="8FB4FF", navy_lo="232A66").items()})
G3 = K3
@contextmanager
def moved(m, M):
    """like props.moved, but mirroring (a negative scale) keeps the faces looking outward"""
    n0 = {k: (len(L["v"]), len(L["f"])) for k, L in m.L.items()}; yield
    for k, L in m.L.items():
        v0, f0 = n0.get(k, (0, 0)); L["v"][v0:] = [tuple(M @ V(p)) for p in L["v"][v0:]]
        if M.to_3x3().determinant() < 0: L["f"][f0:] = [q[::-1] for q in L["f"][f0:]]; L["c"][f0:] = [q[::-1] for q in L["c"][f0:]]
SILV = dict(col="stone", hi="white", lo="stone_lo"); GEM = lambda a, b, d: dict(col=a, hi=b, lo=d)
def star(r, n=5, q=.5, a=PI / 2): return [((r if i % 2 == 0 else r * q) * math.cos(a + PI * i / n), (r if i % 2 == 0 else r * q) * math.sin(a + PI * i / n)) for i in range(2 * n)]
def gem(m, r, h, at, rot=(0, 0, 0), n=6, **k): return m.lathe([(0, 0), (r * .62, h * .12), (r, h * .45), (r * .5, h * .82), (0, h)], at, rot, n, smooth=False, **k)
def bow(m, at, s, k, knot=None):
    """a plump ribbon bow lying over the lid, seen from the front"""
    x, y, z = at
    for a in (-1, 1):
        with moved(m, Matrix.Translation((x, y, z)) @ Matrix.Rotation(a * -.42, 4, "Y") @ Matrix.Diagonal((a, 1, 1, 1))):
            pr = [(0, 0), (.35, .16), (.8, .34), (1.1, .30), (1.22, 0), (1.1, -.30), (.8, -.34), (.35, -.16)]
            R = [(px * s, pz * s) for px, pz in pr]; fr = m.block if False else None
            block(m, R[::-1] if False else R[::-1], .52 * s, (0, .26 * s, .16 * s), FRONT, bevel=.11 * s, **k)
            block(m, [(.42 * s, -.10 * s), (.95 * s, -.17 * s), (.95 * s, .17 * s), (.42 * s, .10 * s)], .08, (0, -.27 * s, .16 * s), FRONT, bevel=.02, col=k["lo"], hi=k["col"], lo=k["lo"])
        m.box((.34 * s, .30 * s, .8 * s), (x + a * .42 * s, y - .15 * s, z - .42 * s), (0, a * -.5, 0), bevel=.06 * s, **k)
    m.box((.44 * s, .62 * s, .46 * s), (x, y, z - .06 * s), bevel=.13 * s, **(knot or k))
def catbox(name, body, trim, ears_, inner, paw_, seed=1, lidc=None, strap=None, corner=True, rim=True, topper=None, glow=None, band=None, face="plate", mark=None):
    """the shared shape. body, trim ...: colour dicts"""
    m = Model(name, seed); lidc = lidc or body; H = 2.8
    m.box((3.26, 3.26, 2.25), (0, 0, .02), bevel=.2, taper=1.02, **body)
    m.box((3.44, 3.44, .34), (0, 0, 0), bevel=.1, **trim)                                                         # foot rim
    if corner:
        for a in (-1, 1):
            for b in (-1, 1): m.box((.5, .5, 2.02), (a * 1.52, b * 1.52, .2), bevel=.11, **trim)
    m.box((3.62, 3.62, .62), (0, 0, 2.14), bevel=.17, **lidc)                                                     # lid
    if rim: m.box((3.70, 3.70, .2), (0, 0, 2.17), bevel=.07, **trim)
    if strap:                                                                                                     # ribbon round the box
        m.box((.72, 3.70, .12), (0, 0, 2.70), bevel=.05, **strap); m.box((3.70, .72, .11), (0, 0, 2.70), bevel=.05, **strap)
        for b in (-1, 1): m.box((.72, .2, 2.62), (0, b * 1.77, .08), bevel=.05, **strap); m.box((.2, .72, 2.62), (b * 1.77, 0, .08), bevel=.05, **strap)
    for a in (-1, 1):
        ear(m, (a * 1.08, .18, 2.66), 1.14, 1.20, .62, (.0, a * .13, 0), inner=inner, **ears_)
        for b in (-.52, .52): m.lathe([(.23, 0), (.17, .07), (0, .03)], (a * 1.62, b, 1.55), (0, a * PI / 2, 0), 10, smooth=False, **trim); m.lathe([(.15, .055), (0, .06)], (a * 1.63, b, 1.55), (0, a * PI / 2, 0), 8, smooth=False, col=body["lo"], hi=body["lo"], lo=c(body["lo"]) * .7)      # breathing holes
    pl = [(.86 * math.cos(t) * 1.0, .80 * math.sin(t)) for t in np.linspace(0, 2 * PI, 17)[:-1]]
    if face == "plate": block(m, pl, .2, (0, -1.66 - (.14 if strap else 0), 1.18), FRONT, bevel=.07, **trim)
    yf = -1.66 - (.14 if strap else 0) - (.2 if face == "plate" else -.0)
    m.on("Glow", material="Neon", ao=False) if glow else None
    if mark: mark(m, yf)
    else: pawp(m, .60 if face == "plate" else .78, (0, yf + .02, 1.17), h=.12, n=9, **(glow or paw_))
    m.on("Main")
    if topper: topper(m)
    return cull(m, ground=False)
def tape(m, k, dark, cross=False):
    """packing tape over the lid, folded down front and back; dark: the zigzag printed on it"""
    m.box((.66, 3.70, .06), (0, 0, 2.745), bevel=.02, **k); [m.box((.66, .06, .82), (0, b * 1.835, 1.98), bevel=.02, **k) for b in (-1, 1)]
    if cross: m.box((3.70, .5, .05), (0, .75, 2.745), bevel=.02, **k); [m.box((.06, .5, .7), (b * 1.835, .75, 2.08), bevel=.02, **k) for b in (-1, 1)]
    if dark: [pawp(m, .17, (0, y, 2.80), (0, 0, 0), h=.03, n=7, col=dark, hi=dark, lo=dark) for y in (-1.25, -.55, .15, .85, 1.45)]
CARD = dict(col="B57B50", hi="E2AF7C", lo="8A5842")
def cardcat(name, tp, dark, paw_, inner, more, cross=False):
    """Common, Uncommon and Rare: the same cardboard box, told apart by its tape, paw and stickers (owner decision 2026-12-22)"""
    def top(m): tape(m, tp, dark, cross); more(m)
    return catbox(name, G3("card"), CARD, G3("card"), inner, paw_, corner=False, rim=False, topper=top, face=None)
def sticker(m, x, z, r, shape, k, side=0):
    """a flat sticker on the front (side 0), right (1), back (2) or left (3) of the box"""
    with moved(m, Matrix.Rotation(side * PI / 2, 4, "Z")): block(m, [(px * r * 1.22, py * r * 1.22) for px, py in shape], .05, (x, -1.655, z), FRONT, bevel=.015, **CREAM); block(m, [(px * r, py * r) for px, py in shape], .05, (x, -1.70, z), FRONT, bevel=.015, **k)
LEAF_ = [(0, -1), (.5, -.55), (.68, 0), (.5, .5), (0, 1.05), (-.5, .5), (-.68, 0), (-.5, -.55)]
HEART_ = [(0, -.95), (.62, -.32), (.92, .22), (.78, .66), (.42, .78), (0, .42), (-.42, .78), (-.78, .66), (-.92, .22), (-.62, -.32)]
def b_common():
    def more(m): [m.box((.5, .07, .1), (-1.12, -1.63, z), bevel=.02, col="card_lo", hi="card_lo", lo="card_lo") for z in (.42, .62)]
    return cardcat("BoxCommon", CREAM, "E2CBB4", dict(col="7A4E44", hi="9A6A58", lo="5E3A3A"), "F6CFAF", more)
def b_uncommon():
    def more(m):
        sticker(m, -1.12, .62, .30, LEAF_, G3("mint")); sticker(m, 1.12, 1.55, .24, LEAF_, G3("mint")); sticker(m, 0, 1.25, .55, LEAF_, G3("mint"), 2)
        m.tube([(0, .1, 2.78), (.05, .1, 3.02), (.0, .05, 3.2)], [.09, .08, .05], 6, **G3("mint"))
        for a in (-1, 1): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=2, radius=1); bm.transform(Matrix.Diagonal((.24, .1, .40, 1))); m.add(bm, "mint", hi="mint_hi", lo="mint_lo", M=mat((0, .06, 3.1), (0, a * .95, 0)) @ mat((0, 0, .38)), smooth=True)
    return cardcat("BoxUncommon", G3("mint"), "2F8E5E", dict(col="mint", hi="mint_hi", lo="mint_lo"), "B4F09A", more)
def b_rare():
    def more(m):
        for x, z, r in ((-1.12, .60, .30), (1.14, 1.62, .24), (1.10, .48, .17)): sticker(m, x, z, r, star(1), G3("sky"))
        sticker(m, 0, 1.25, .62, star(1), G3("sky"), 2); sticker(m, -.6, .6, .26, star(1), G3("sky"), 1); sticker(m, .6, .6, .26, star(1), G3("sky"), 3)
        with moved(m, Matrix.Translation((0, .75, 2.93)) @ Matrix.Diagonal((.62, .62, .62, 1))): bow(m, (0, 0, 0), 1, G3("sky"))
    return cardcat("BoxRare", G3("sky"), "3565C9", G3("sky"), "sky_hi", more, cross=True)
def white(x="white"): return dict(col="cream", hi="white", lo="cream_lo")
def dots(m, k, shape=None):
    """printed wrapping paper: dots or stars on every side, clear of the ribbon"""
    for sd in range(4):
        with moved(m, Matrix.Rotation(sd * PI / 2, 4, "Z")):
            for x, z, r in ((-1.18, 1.72, .17), (-.78, 1.18, .13), (-1.24, .72, .15), (1.18, 1.72, .15), (.80, .70, .17), (1.26, 1.10, .13)):
                if sd % 2 and abs(z - 1.55) < .3: continue
                block(m, [(px * r, py * r) for px, py in (shape or [(math.cos(t), math.sin(t)) for t in np.linspace(0, 2 * PI, 9)[:-1]])], .05, (x, -1.645, z), FRONT, bevel=.015, **k)
def b_epic():
    def top(m): dots(m, dict(col="viol_hi", hi="white", lo="viol_hi")); bow(m, (0, 0, 2.98), 1.02, PI_)
    return catbox("BoxEpic", G3("viol"), dict(col="viol_hi", hi="white", lo="viol"), G3("viol"), "viol_hi", G3("viol"), corner=False, rim=False, strap=PI_, topper=top)
def b_legendary():
    RB = dict(col="ruby", hi="ruby_hi", lo="ruby_lo")
    def top(m): dots(m, dict(col="FFF1C4", hi="white", lo="FFE08A"), star(1.25)); bow(m, (0, .1, 3.0), 1.05, RB); m.lathe([(0, 0), (.36, .02), (.40, .1), (.34, .2), (.28, .46), (.12, .6), (0, .62)], (0, -.70, 2.78), (-.25, 0, 0), 12, **GD); m.ball(.09, (0, -.80, 2.78), sub=1, **G3("gold"))
    return catbox("BoxLegendary", G3("sun"), white(), G3("sun"), "FFF1C4", G3("sun"), corner=False, rim=False, strap=RB, topper=top)
def crown_(m, z, r, k, gem_):
    m.lathe([(r * .9, 0), (r, .04), (r, .24), (r * .92, .28)], (0, 0, z), n=16, smooth=False, **k); m.lathe([(r * .92, .27), (r * .1, .22), (0, .22)], (0, 0, z), n=12, smooth=False, **gem_)
    for i in range(6):
        a = i * PI / 3 + PI / 6; m.box((r * .62, .15, .5), (r * .92 * math.cos(a), r * .92 * math.sin(a), z + .2), (0, 0, a + PI / 2), bevel=.04, taper=.18, **k); m.ball(.11, (r * .92 * math.cos(a), r * .92 * math.sin(a), z + .74), sub=1, **k)
def b_mythic(): return catbox("BoxMythic", G3("ruby"), GD, G3("ruby"), "ruby_hi", G3("ruby"), glow=dict(col="FFD8B0", hi="FFF2D0", lo="FFB38A"), topper=lambda m: crown_(m, 2.74, .74, GD, dict(col="ruby", hi="ruby_hi", lo="ruby_lo")))
def b_cosmic():
    def top(m):
        m.ball(.46, (0, .05, 3.24), sub=2, col="pink", hi="FFD9B8", lo="viol"); m.lathe([(.60, -.03), (.88, 0), (.60, .04)], (0, .05, 3.24), (.28, .35, 0), 18, smooth=False, **GD)
        m.on("Glow", material="Neon", ao=False)
        for x, y, z, r, rot in ((-1.02, -1.70, 1.92, .2, FRONT), (1.08, -1.70, .62, .17, FRONT), (-1.05, -1.70, .55, .12, FRONT), (1.70, 0, .72, .22, (PI / 2, 0, PI / 2)), (1.70, .9, 1.0, .13, (PI / 2, 0, PI / 2)), (-1.70, 0, .72, .22, (PI / 2, 0, -PI / 2)), (-1.70, -.9, 1.0, .13, (PI / 2, 0, -PI / 2)), (.9, 1.70, 1.8, .2, BACK), (-.7, 1.70, 1.0, .3, BACK), (.4, 1.70, .7, .13, BACK)): m.slab(star(r, 4 if r < .15 else 5, .45), .1, (x, y * .985, z), rot, bevel=0, col="FFF0B8", hi="FFFFFF", lo="FFD98A")
        m.on("Main")
    return catbox("BoxCosmic", G3("cosmos"), G3("cosmos", col="7C6BF2"), G3("cosmos"), "pink_hi", None, glow=dict(col="FFC8F0", hi="FFFFFF", lo="E08BFF"), topper=top)
def ring_(m, R, r, at, rot, k, n=26, w=5): M = mat(at, rot); m.tube([tuple(M @ V((R * math.cos(t), R * math.sin(t), 0))) for t in np.linspace(0, 2 * PI, n)], r, w, smooth=False, **k)
def b_secret():
    """a black vault: a glowing cat's eye that watches you, cracks full of light, claws round a dark crystal, shards hovering round it"""
    GL = dict(col="A66BFF", hi="E7D0FF", lo="7A3BF0")
    def eye(m, yf):
        n = 9; X = np.linspace(-1, 1, n); lid = lambda q: [(x * q, .62 * q * (1 - abs(x) ** 2.1) + .16 * x * q) for x in X] + [(x * q, -.50 * q * (1 - abs(x) ** 2.1) + .16 * x * q) for x in X[::-1][1:-1]]
        m.on("Main"); block(m, lid(1.42), .24, (0, -1.60, 1.18), FRONT, bevel=.08, **SILV); m.on("Glow", material="Neon", ao=False); block(m, lid(1.12), .10, (0, -1.80, 1.18), FRONT, bevel=.02, **GL)
        m.on("Main"); block(m, [(0, -.50), (.17, -.1), (.17, .16), (0, .58), (-.17, .16), (-.17, -.1)], .10, (0, -1.86, 1.18), FRONT, bevel=.02, col="night_lo", hi="night_lo", lo="night_lo")
    def top(m):
        m.on("Glow", material="Neon", ao=False); K = dict(smooth=False, **GL)
        for sd in range(4):      # cracks on the lid and down every side
            with moved(m, Matrix.Rotation(sd * PI / 2, 4, "Z")):
                for q in ([(-1.0, -1.66, 2.0), (-1.18, -1.67, 1.66), (-.98, -1.67, 1.46)], [(1.15, -1.66, .40), (.98, -1.67, .66), (1.22, -1.67, .92)], [(-1.1, -1.66, .38), (-1.26, -1.67, .7)]): m.tube(q, [.075, .055, .03][:len(q)], 4, **K)
                m.tube([(-.85, -1.80, 2.72), (-.55, -1.2, 2.74), (-.72, -.75, 2.74), (-.3, -.2, 2.74)], [.09, .08, .07, .05], 4, **K)
        gem(m, .50, 1.55, (0, 0, 2.86), n=6, **GL)
        for a, h in ((.5, .95), (2.2, .8), (3.9, .9), (5.3, .7)): gem(m, .22, h, (.42 * math.cos(a), .42 * math.sin(a), 2.8), (-math.sin(a) * .5, math.cos(a) * .5, 0), 5, **GL)
        for i in range(7):      # hovering shards
            a = -PI / 2 + .75 + i * (2 * PI - 1.5) / 6; z = 1.2 + .55 * math.sin(i * 2.4); gem(m, .15 + .05 * (i % 2), .75, (2.55 * math.cos(a), 2.55 * math.sin(a), z), (.35 * math.sin(i), .3 * math.cos(i * 2), 0), 5, **GL)
        m.on("Main")
        for i in range(4): a = i * PI / 2 + PI / 4; q = lambda r, z: (r * math.cos(a), r * math.sin(a), z); m.tube([q(1.55, 2.72), q(1.02, 3.0), q(.86, 3.5), q(.52, 3.92)], [.24, .22, .16, .04], 6, **SILV)
        for a in (-1, 1):
            for b in (-1, 1): m.lathe([(.26, 0), (.2, .14), (0, .62)], (a * 1.74, b * 1.74, 2.42), (-b * .85, a * .85, 0), 6, smooth=False, **SILV)      # spikes on the corners
    return catbox("BoxSecret", G3("night"), dict(col="7F789F", hi="C9C2E2", lo="4A4468"), G3("night"), "A66BFF", None, seed=5, glow=GL, topper=top, face=None, mark=eye)
def b_eternal():
    """out of time: two bright rings turn round it, a crystal garden grows from the lid and the corners"""
    GL = dict(col="4FE6CF", hi="E4FFF9", lo="1FB8AE")
    def sign(m, yf):
        m.on("Main"); m.lathe([(0, 0), (.98, 0), (.98, .12), (.84, .2), (0, .2)], (0, -1.62, 1.2), FRONT, 18, smooth=False, **white()); m.on("Glow", material="Neon", ao=False)
        m.tube([(.62 * math.sin(t), -1.90, 1.2 + .62 * math.sin(t) * math.cos(t)) for t in np.linspace(0, 2 * PI, 25)], .11, 6, **GL)
    def top(m):
        m.on("Glow", material="Neon", ao=False)
        for x, y, h, r, t in ((0, 0, 1.9, .42, 0), (-.55, .12, 1.25, .30, -.30), (.58, .05, 1.35, .30, .30), (.12, .58, 1.0, .26, 0), (-.12, -.56, .85, .24, 0), (-.95, -.1, .7, .2, -.6), (.98, .1, .7, .2, .6)): gem(m, r, h, (x, y, 2.66), (-y * .7, t, 0), 6, **GL)
        for a in (-1, 1):
            for b in (-1, 1): [gem(m, r, h, (a * 1.62, b * 1.62, z), (-b * q, a * q, 0), 5, **GL) for r, h, z, q in ((.26, .95, .1, .75), (.17, .62, .5, 1.15))]
        for t in (0, PI / 2, PI, -PI / 2): p = mat((0, 0, 1.5), (.42, 0, 0)) @ V((2.72 * math.cos(t), 2.72 * math.sin(t), 0)); m.ball(.20, tuple(p), sub=1, **GL)
        m.on("Main"); ring_(m, 2.72, .10, (0, 0, 1.5), (.42, 0, 0), GD); ring_(m, 2.72, .10, (0, 0, 1.5), (-.42, .12, 0), white())
        m.lathe([(1.18, 0), (1.32, .08), (1.26, .24), (1.0, .26)], (0, 0, 2.70), n=16, smooth=False, **GD)
    return catbox("BoxEternal", G3("teal"), white(), G3("teal"), "D8FFF6", None, glow=GL, topper=top, face=None, mark=sign)
def b_divine():
    """heaven's own: great wings, a halo with sun rays, a crown, resting on a cloud"""
    GL = dict(col="FFD35C", hi="FFF6C8", lo="FFB02E")
    def sun_(m, yf):
        m.on("Main"); [block(m, [(-.13, .78), (.13, .78), (0, 1.22)], .12, (0, -1.68, 1.22), (PI / 2, i * PI / 5, 0), bevel=.03, **GD) for i in range(10)]; m.lathe([(0, 0), (.86, 0), (.86, .14), (.74, .22), (0, .22)], (0, -1.64, 1.22), FRONT, 20, smooth=False, **GD)
        m.on("Glow", material="Neon", ao=False); pawp(m, .60, (0, -1.85, 1.20), h=.12, n=9, **GL)
    def top(m):
        m.on("Glow", material="Neon", ao=False); H = 4.55; ring_(m, .98, .12, (0, .15, H), (.16, 0, 0), GL, 22, 6)
        for i in range(12): a = i * PI / 6; r0, r1 = 1.24, 1.92 if i % 2 == 0 else 1.55; M = mat((0, .15, H), (.16, 0, a)); m.tube([tuple(M @ V((r, 0, 0))) for r in (r0, r1)], [.10, .02], 5, smooth=False, **GL)
        m.on("Main"); crown_(m, 2.74, .86, GD, dict(col="FFB7D5", hi="white", lo="F58CC0"))
        for a in (-1, 1):
            with moved(m, Matrix.Translation((a * 1.70, .35, 1.35)) @ Matrix.Rotation(a * -.25, 4, "Z") @ Matrix.Diagonal((a, 1, 1, 1))):
                for row, (sc, y0) in enumerate(((1.0, .16), (.62, -.08))):
                    for i, (ln, ang, w) in enumerate(((3.0, 1.12, .66), (2.95, .80, .68), (2.6, .47, .66), (2.1, .14, .60), (1.6, -.20, .54), (1.1, -.58, .46))):
                        ln *= sc; o = [(0, -w * .3), (ln * .55, -w * .5), (ln * .9, -w * .36), (ln, 0), (ln * .86, w * .36), (ln * .5, w * .46), (0, w * .3)]
                        block(m, o, .2, (0, y0 - i * .05, 0), (PI / 2, -ang, 0), bevel=.07, **(dict(col="ivory", hi="white", lo="ivory_lo") if row == 0 else dict(col="FFF3C9", hi="white", lo="gold_hi")))
                m.ball((.42, .34, .56), (.05, 0, .05), sub=2, **GD)
        for i in range(11): a = i * 2 * PI / 11; m.ball((.72, .72, .50), (1.86 * math.cos(a), 1.86 * math.sin(a), .20 + .08 * (i % 2)), sub=1, col="white", hi="white", lo="D9D6F5")      # the cloud
    return catbox("BoxDivine", G3("ivory"), GD, G3("ivory"), "FFD9E6", None, glow=GL, topper=top, face=None, mark=sun_)

# ---------------------------------------------------------------- bed sign (front -Y; the board that shows the text is 11 x 5, z 4.7 to 9.7, its face at y -.4)
def bedsign():
    m = Model("BedSignFrame", 91); X, z0, z1 = 5.5, 4.7, 9.7
    for s in (-1, 1): signpost(m, s * 4.2, .95, 9.6, 1.0, cap=False); m.box((1.5, 1.4, .4), (s * 4.2, .95, z1 + .55), bevel=.12, **WOOD)
    A, B = [(-X - .62, z0 - .62), (X + .62, z0 - .62), (X + .62, z1 + .62), (-X - .62, z1 + .62)], [(-X, z0), (X, z0), (X, z1), (-X, z1)]
    strip(m, A, B, 1.0, (0, .38, 0), bevel=.2, closed=True, **PI_); m.box((2 * X + 1.0, .3, z1 - z0 + 1.0), (0, .55, z0 - .5), bevel=.1, **DKW)
    for a in (-1, 1):
        ear(m, (a * 3.55, .1, z1 + .45), 2.5, 2.1, 1.1, (0, a * .12, 0), inner="blossom_hi", **PI_)
        m.lathe([(.36, 0), (.30, .16), (0, .22)], (a * (X + .3), -.6, z0 - .3), FRONT, 10, **GD)
    block(m, [(1.05 * math.cos(t), .92 * math.sin(t)) for t in np.linspace(0, 2 * PI, 17)[:-1]], .34, (0, -.5, z1 + .5), FRONT, bevel=.12, **CREAM); pawp(m, .62, (0, -.83, z1 + .5), h=.12, n=9, **PI_)
    return cull(m)

# ---------------------------------------------------------------- dock rails (3.2 high; the rail piece is 4 long along x, stretched to fit)
def rope(m, pts, r, n=6): return m.tube(pts, r, n, col="path", hi="path_hi", lo="path_lo")
def railpost():
    m = Model("DockPost", 92); m.box((.72, .72, 3.0), (0, 0, 0), bevel=.12, taper=.94, wob=.02, **WOOD); m.box((1.0, 1.0, .34), (0, 0, 2.95), bevel=.11, col="wood_hi", hi="wood_hi", lo="wood"); m.ball((.3, .3, .24), (0, 0, 3.4), sub=1, **PI_)
    m.lathe([(.52, 0), (.6, .1), (.54, .2), (.6, .3), (.52, .4)], (0, 0, 1.62), (0, 0, PI / 4), 8, smooth=False, col="path", hi="path_hi", lo="path_lo"); return cull(m)
def railseg():
    m = Model("DockRail", 93); m.box((4.0, .34, .46), (0, 0, 2.38), bevel=.1, **WOOD); rope(m, [(x, 0, 1.18 + .34 * (x / 2) ** 2 * 1.6) for x in np.linspace(-2, 2, 7)], .13); return cull(m)
def raillamp():
    m = Model("DockLamp", 94); m.box((.95, .95, .7), (0, 0, 0), bevel=.14, **WOOD); m.box((.62, .62, 5.0), (0, 0, .2), bevel=.1, taper=.9, wob=.02, **WOOD); m.lathe([(.46, 0), (.54, .1), (.48, .2), (.54, .3), (.46, .4)], (0, 0, 1.62), (0, 0, PI / 4), 8, smooth=False, col="path", hi="path_hi", lo="path_lo"); lantern(m, (0, 0, 5.15), .58, plain=True); return cull(m)
def bollard():
    m = Model("Bollard", 95); m.lathe([(.62, -.4), (.58, 1.1), (.80, 1.25), (.80, 1.5), (.62, 1.66), (0, 1.72)], n=10, smooth=False, **WOOD); m.lathe([(.60, .5), (.74, .6), (.66, .7), (.76, .82), (.66, .92), (.74, 1.02), (.58, 1.1)], n=10, smooth=False, col="path", hi="path_hi", lo="path_lo"); return cull(m)

# ---------------------------------------------------------------- the sailboat
def sailboat():
    m = Model("Sailboat", 96); L0, L1 = -8.6, 8.2; NS, NK = 13, 9
    hw = lambda t: 2.95 * (1 - max(0, (t - .42) / .58) ** 2.3) * (.80 + .20 * min(1, t / .3)); top = lambda t: 1.95 + 1.5 * max(0, (t - .45) / .55) ** 2 + .45 * max(0, (.25 - t) / .25) ** 2; bot = lambda t: -1.5 + 2.2 * max(0, (t - .72) / .28) ** 2 + .7 * max(0, (.2 - t) / .2) ** 2
    def ring(t, inset=0, zt=None):
        w, a, b = max(hw(t) - inset, .04), (top(t) if zt is None else zt), bot(t); y = L0 + (L1 - L0) * t + .9 * max(0, (t - .75) / .25) ** 2; R = []
        for i in range(NK): u = -1 + 2 * i / (NK - 1); s = abs(u); x = math.copysign(w * min(1, (s ** .55)), u) if s else 0; z = b + (a - b) * s ** 2.1; R.append((x, y + (.9 * s ** 2 * t ** 6), z))
        return R
    bm = bmesh.new(); T = bm.faces.layers.int.new("edge"); RR = [[bm.verts.new(p) for p in ring(i / (NS - 1))] for i in range(NS)]
    for a, b in zip(RR, RR[1:]): [bm.faces.new([a[i], a[i + 1], b[i + 1], b[i]]) for i in range(NK - 1)]
    bm.faces.new(RR[0]); bmesh.ops.triangulate(bm, faces=[f for f in bm.faces if len(f.verts) > 4]); bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    if sum(f.normal.z * f.calc_area() for f in bm.faces) > 0: bmesh.ops.reverse_faces(bm, faces=bm.faces)
    m.add(bm, "cream", hi="white", lo="pink", smooth=True)
    m.tube([(0, y + .03, z) for x, y, z in sorted(ring(1)[:NK // 2 + 1], key=lambda q: q[2])], .13, 6, smooth=False, **CREAM)      # the stem closes the bow
    wid = lambda t, z: hw(t) * min(1, max((z - bot(t)) / (top(t) - bot(t)), .02) ** (.55 / 2.1)); yy = lambda t, z: L0 + (L1 - L0) * t + .9 * max(0, (t - .75) / .25) ** 2 + .9 * max((z - bot(t)) / (top(t) - bot(t)), 0) ** (2 / 2.1) * t ** 6
    # inside of the hull above the deck, thick rail, two painted planks
    ts = [i / (NS - 1) for i in range(NS)]; edge = lambda s, q, dz: [(s * max(hw(t) - q, .02), ring(t)[-1][1], top(t) + dz) for t in ts]
    for s in (-1, 1):
        A, B = edge(s, .3, 0), edge(s, .42, 0); bm = bmesh.new(); U = [bm.verts.new(p) for p in A]; D = [bm.verts.new((s * max(wid(t, 1.0) - .14, .02), yy(t, 1.0) - .05, 1.0)) for t in ts]
        for i in range(NS - 2): q = [U[i], U[i + 1], D[i + 1], D[i]]; bm.faces.new(q if s < 0 else q[::-1])
        m.add(bm, "wood", hi="wood_hi", lo="wood_lo")
        m.tube(edge(s, .08, .06), .3, 6, smooth=False, **PI_)
        m.tube([(s * (wid(t, top(t) - .8) + .03), yy(t, top(t) - .8), top(t) - .8) for t in ts[:-1]] + [(0, yy(1, top(1) - .8) + .1, top(1) - .8)], .15, 5, smooth=False, **G3("blue"))
    m.tube([(-hw(0) + .08, L0, top(0) + .06), (0, L0 - .15, top(0) + .2), (hw(0) - .08, L0, top(0) + .06)], .3, 6, smooth=False, **PI_); m.box((2 * wid(0, .95) - .3, .2, 1.4), (0, L0 + .16, .95), bevel=.05, **WOOD)
    # deck planks
    n = 15
    for i in range(n):
        t0 = .015 + .915 * i / n; t1 = .015 + .915 * (i + 1) / n; ya, yb = ring(t0)[-1][1] + .02, ring(t1)[-1][1] - .06; w0, w1 = max(wid(t0, .95) - .16, .1), max(wid(t1, .95) - .16, .1); m.slab([(-w0, ya), (w0, ya), (w1, yb), (-w1, yb)], .22, (0, 0, .93), bevel=.05, col=P["wood"] * m.rng.uniform(.94, 1.07), hi="wood_hi", lo="wood_lo")
    # cabin with a round window, a striped roof and ears
    m.box((3.5, 3.3, 2.5), (0, 1.95, 1.1), bevel=.24, taper=.95, **CREAM); m.box((3.66, 3.46, .36), (0, 1.95, 1.12), bevel=.1, **G3("blue"))
    m.box((4.3, 4.1, .55), (0, 1.95, 3.5), bevel=.2, taper=.9, **PI_); m.box((3.3, 3.1, .3), (0, 1.95, 3.98), bevel=.12, **TRIM)
    for a in (-1, 1): ear(m, (a * 1.25, 1.2, 3.95), 1.6, 1.7, .9, (0, a * .14, 0), inner="blossom_hi", **PI_)
    m.box((1.35, .2, 1.9), (-.7, .28, 1.12), bevel=.08, **WOOD); m.ball(.1, (-.25, .15, 2.0), sub=1, **GD)
    for a in (-1, 1):
        for y in (1.1, 2.8): m.lathe([(.55, 0), (.55, .12), (.42, .18), (.38, .06)], (a * 1.70, y, 2.35), (0, a * PI / 2, 0), 12, smooth=False, **GD); m.lathe([(.44, 0), (.42, .1), (0, .12)], (a * 1.70, y, 2.35), (0, a * PI / 2, 0), 12, col='glass', hi='white', lo='water')
    # bow: a little cat's face looking ahead
    # (2026-12-22: a figurehead bust. The rails and the stem end inside the round pink cap; the chest, collar and head stand on
    # top of it, so nothing of the boat goes through the head)
    m.ball((.74, 1.0, .52), (0, 9.72, 3.5), sub=3, **PI_); m.lathe([(.78, 0), (.72, .35), (.60, .75), (.52, 1.15), (.40, 1.4)], (0, 9.62, 3.62), n=14, **CREAM)
    m.lathe([(.56, -.13), (.68, -.09), (.70, .04), (.62, .13), (.52, .14)], (0, 9.62, 4.62), n=14, **G3("blue"))
    m.ball(.2, (0, 10.36, 4.46), sub=2, **GD); m.ball((.055, .05, .055), (0, 10.55, 4.42), sub=1, col="iron", hi="iron", lo="iron_lo")
    with moved(m, Matrix.Translation((0, 9.72, 5.52)) @ Matrix.Rotation(PI, 4, "Z") @ Matrix.Diagonal((1.45, 1.45, 1.45, 1))):
# round head, ears, blush, happy closed eyes, a soft muzzle with a small nose and a "w" smile
        m.ball((.82, .64, .70), sub=3, **CREAM); [ear(m, (a * .46, .04, .44), .60, .62, .36, (0, a * .25, 0), inner="blossom", col="cream", hi="white", lo="cream_lo") for a in (-1, 1)]
        on = lambda x, z, d=0: (x, -.64 * math.sqrt(max(1 - (x / .82) ** 2 - (z / .70) ** 2, 0)) - d, z)
        for a in (-1, 1):
            m.tube([on(a * (.36 + .15 * math.cos(t)), .06 + .11 * math.sin(t), .012) for t in np.linspace(PI, 0, 7)], .030, 5, col="iron", hi="iron", lo="iron_lo", smooth=False); m.ball((.11, .035, .065), on(a * .56, -.14, -.005), sub=1, col="blossom", hi="blossom", lo="blossom")
            m.ball((.17, .13, .12), (a * .125, -.565, -.19), sub=2, col="white", hi="white", lo="cream")
            m.tube([(a * .125 * (1 - math.cos(t)) , -.688 + .035 * (1 - math.sin(t)) , -.185 - .075 * math.sin(t)) for t in np.linspace(0, PI, 6)], .018, 4, col="iron", hi="iron", lo="iron_lo", smooth=False)
        m.lathe([(0, 0), (.085, .02), (.055, .07), (0, .085)], (0, -.655, -.085), (PI / 2, 0, PI / 2), 6, sx=.75, col="pink", hi="pink_hi", lo="pink_lo", smooth=False)
    m.tube([(0, 8.0, 3.0), (0, 7.75, 4.75)], .07, 4, col="path")      # the front sail is tied to the rail behind the head: no pole through it
    # mast, boom, ropes
    m.lathe([(.36, .9), (.30, 10), (.2, 19.0), (0, 19.2)], (0, 4.4, 0), n=8, **WOOD); m.lathe([(.5, 0), (.55, .3), (.38, .5)], (0, 4.4, 1.1), n=8, smooth=False, **GD); m.tube([(0, 4.2, 7.3), (0, -5.6, 7.55)], [.22, .16], 6, **WOOD); m.ball(.24, (0, -5.7, 7.55), sub=1, **GD); m.ball(.34, (0, 4.4, 19.3), sub=1, **GD)
    m.tube([(0, -8.3, 2.5), (0, -5.5, 7.5)], .06, 4, col="path"); m.tube([(0, 4.4, 18.6), (0, -8.4, 2.6)], .05, 4, col="path")
    for a in (-1, 1): m.tube([(a * .1, 4.4, 15.5), (a * 2.65, 3.4, 2.2)], .06, 4, col="path")
    # helm: the wheel stands at the back of the cabin, in front of the rider
    m.box((.5, .5, 2.1), (1.65, -.35, 1.1), bevel=.1, taper=.8, **WOOD); M = (PI / 2, 0, 0); at = (1.65, -.72, 3.25)
    m.tube([(at[0] + .82 * math.cos(t), at[1], at[2] + .82 * math.sin(t)) for t in np.linspace(0, 2 * PI, 17)], .11, 6, **WOOD); m.lathe([(.24, -.1), (.24, .1), (0, .16)], at, FRONT, 8, smooth=False, **GD)
    for i in range(6): a = i * PI / 3; m.tube([(at[0], at[1], at[2]), (at[0] + 1.12 * math.cos(a), at[1], at[2] + 1.12 * math.sin(a))], .065, 5, **WOOD); m.ball(.12, (at[0] + 1.12 * math.cos(a), at[1], at[2] + 1.12 * math.sin(a)), sub=1, **PI_)
    # the cat's bench at the stern, lantern, rudder, life ring
    m.box((3.2, 1.7, .75), (0, -6.5, 1.1), bevel=.12, **WOOD); m.box((2.7, 1.5, .40), (0, -6.5, 1.81), bevel=.17, **PI_); m.tube([(2.0, -8.2, 2.3), (2.0, -8.2, 4.2)], .13, 6, **WOOD); lantern(m, (2.0, -8.2, 4.15), .46, plain=True); m.box((.28, 1.0, 2.9), (0, -8.95, -1.1), bevel=.1, **WOOD)
    # sails: bellied cloth with a paw
    m.on("Cloth", two=True)
    def sail(P0, P1, P2, belly, col, hi, lo, sc=None):
        """a triangle P0 (tack), P1 (clew), P2 (head) that bulges to +x"""
        bm = bmesh.new(); N = 9; P0, P1, P2 = V(P0), V(P1), V(P2); vs = {}
        for i in range(N + 1):
            for j in range(N + 1 - i): u, v = i / N, j / N; w = 1 - u - v; p = P0 * w + P1 * u + P2 * v; p = p + V((belly * (27 * u * v * w * .75 + 1.2 * u * w), 0, 0)); vs[i, j] = bm.verts.new(p)
        for i in range(N):
            for j in range(N - i): bm.faces.new([vs[i, j], vs[i + 1, j], vs[i, j + 1]]); (i + j < N - 1) and bm.faces.new([vs[i + 1, j], vs[i + 1, j + 1], vs[i, j + 1]])
        m.add(bm, col, hi=hi, lo=lo, smooth=True)
        f = lambda u, v: P0 * (1 - u - v) + P1 * u + P2 * v + V((belly * (27 * u * v * (1 - u - v) * .75 + 1.2 * u * (1 - u - v)), 0, 0)); return f
    f = sail((0, 4.0, 7.7), (0, -5.2, 7.9), (0, 4.0, 18.3), 1.3, "cream", "white", "FBD3E2"); g = sail((0, 4.9, 7.6), (0, 7.8, 4.8), (0, 4.6, 17.6), .9, "pink_hi", "blossom_hi", "pink")
    m.on("Main")
    for ends in (((0, 0), (1, 0)), ((1, 0), (0, 1))): m.tube([f(*(np.array(ends[0]) * (1 - t) + np.array(ends[1]) * t)) for t in np.linspace(0, 1, 9)], .13, 5, **PI_)
    ctr = f(.27, .30); nx = (f(.32, .30) - f(.22, .30)).normalized(); ny = (f(.27, .35) - f(.27, .25)); ny = (ny - nx * ny.dot(nx)).normalized(); nz = nx.cross(ny); R = Matrix((( nx.x, ny.x, nz.x), (nx.y, ny.y, nz.y), (nx.z, ny.z, nz.z))).to_4x4()
    for s in (1, -1):
        M = Matrix.Translation(ctr) @ R @ Matrix.Diagonal((1, 1, s, 1)); n0 = len(m.L["Main"]["v"]); nf = len(m.L["Main"]["f"]); pawp(m, 1.35, (0, 0, .10), (0, 0, 0), h=.16, n=9, **PI_); m.L["Main"]["v"][n0:] = [tuple(M @ V(p)) for p in m.L["Main"]["v"][n0:]]
        flip = (M.to_3x3().determinant() < 0)
        if flip: L = m.L["Main"]; L["f"][nf:] = [q[::-1] for q in L["f"][nf:]]; L["c"][nf:] = [q[::-1] for q in L["c"][nf:]]
    m.on("Cloth", two=True); m.slab([(0, 0), (-2.0, .45), (0, .9)], .06, (0, 4.3, 18.6), (PI / 2, 0, PI / 2), bevel=0, **PI_); m.on("Main")
    return m

# ---------------------------------------------------------------- fishing rods: hand at the origin, tip at y 6.7, reel under y 1 to 1.5
def rod(name, blank, grip, trim, reel, seed=3, shape=None, extra=None, glow=False, spool="path"):
    m = Model(name, seed); al = (-PI / 2, 0, 0); k = lambda y, z=0, x=0: (x, y, z)
    m.lathe([(0, -1.16), (.2, -1.12), (.26, -.98), (.22, -.82)], k(0), al, 8, **trim); m.lathe([(.17, -.85), (.22, -.6), (.18, -.1), (.21, .35), (.17, .72)], k(0), al, 8, **grip)
    for y in (-.8, .68): m.lathe([(.2, 0), (.25, .05), (.2, .12)], k(y), al, 8, smooth=False, **trim)
    m.lathe([(.16, .7), (.16, 1.4)], k(0), al, 8, **SILV); m.lathe([(.15, 1.36), (.2, 1.5), (.13, 1.86)], k(0), al, 8, **grip)
    # reel
    m.box((.14, .5, .4), (0, 1.04, -.5), bevel=.04, **trim); m.lathe([(0, -.36), (.3, -.32), (.36, 0), (.26, .3)], k(1.0, -.64), al, 10, **reel); m.lathe([(.2, .28), (.33, .3), (.33, .37), (.24, .4), (.24, .58), (.33, .6), (.33, .68), (.18, .74), (0, .76)], k(1.0, -.64), al, 12, smooth=False, col=spool, hi="white", lo=trim["lo"])
    m.tube([(.26, .98, -.64), (.58, .98, -.64), (.62, .98, -.46)], .055, 5, **SILV); m.ball((.13, .13, .17), (.63, .98, -.38), sub=1, **trim); m.tube([(.38 * math.cos(t), 1.62, -.64 + .38 * math.sin(t)) for t in np.linspace(-.9, 1.2, 6)], .035, 4, **SILV)
    # blank and rings
    pts, rr = shape or ([k(1.8), k(3.4), k(5.0), k(6.62)], [.125, .1, .075, .045]); q = np.linspace(0, len(pts) - 1, 15); g = np.arange(len(pts)); pts = [tuple(float(np.interp(t, g, [p[a] for p in pts])) for a in range(3)) for t in q]; rr = [float(np.interp(t, g, rr)) for t in q]; m.tube(pts, rr, 7, **blank)      # many rings, so it can bend (rodrig.py)
    for i, y in enumerate((2.5, 3.7, 4.8, 5.8)):
        s = 1 - i * .16; zz = float(np.interp(y, [p[1] for p in pts], [p[2] for p in pts])); xx = float(np.interp(y, [p[1] for p in pts], [p[0] for p in pts])); m.lathe([(.13 * s + .03, -.07), (.16 * s + .03, 0), (.13 * s + .03, .07)], (xx, y, zz), al, 7, smooth=False, **trim); m.tube([(xx + .11 * s * math.cos(t), y, zz - .27 * s + .11 * s * math.sin(t)) for t in np.linspace(0, 2 * PI, 9)], .028, 4, **SILV)
    m.tube([(.07 * math.cos(t), 6.68, .07 * math.sin(t)) for t in np.linspace(0, 2 * PI, 8)], .032, 4, **SILV)
    if extra: extra(m)
    return cull(m, ground=False)
def leafy(m, at, rot, s, **k): bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=1, radius=1); bm.transform(Matrix.Translation((0, 0, s * .8)) @ Matrix.Diagonal((s * .42, s * .14, s * .85, 1))); m.add(bm, M=mat(at, rot), smooth=True, **(k or G3("mint")))
CORK = dict(col="D8AE7E", hi="F2D3A4", lo="A67A58")
def r1():
    pts = [(0, 1.8, 0), (.1, 2.7, .08), (-.07, 3.6, -.05), (.08, 4.6, .07), (-.03, 5.6, 0), (0, 6.62, 0)]
    def x(m): m.tube([(.09, 2.75, .06), (.3, 3.2, .3)], [.06, .03], 5, **G3("bark")); [leafy(m, p, r, s) for p, r, s in (((.3, 3.2, .3), (-.8, .5, 0), .3), ((-.05, 3.6, .0), (-1.0, -.8, 0), .28), ((.06, 4.6, .1), (-.7, .7, 0), .24), ((.0, -1.05, .1), (.6, .5, 0), .26))]
    return rod("Rod1", G3("bark"), G3("wood"), G3("mint"), G3("wood"), shape=(pts, [.15, .13, .115, .09, .07, .045]), extra=x)
def r2():
    def x(m):
        for y, r in ((2.1, .15), (3.1, .135), (4.2, .115), (5.3, .09), (6.2, .07)): m.lathe([(r - .02, -.07), (r + .035, 0), (r - .02, .07)], (0, y, 0), (-PI / 2, 0, 0), 7, smooth=False, col="bamboo_lo", hi="bamboo", lo="bamboo_lo")
        leafy(m, (0, 3.1, .08), (-.9, .5, 0), .34, **G3("mint")); leafy(m, (0, 3.1, .08), (-.9, -.6, 0), .28, **G3("mint"))
    return rod("Rod2", G3("bamboo"), CORK, dict(col="bamboo_lo", hi="bamboo", lo="3E6B45"), G3("bamboo"), extra=x)
def r3():
    def x(m): m.box((.1, .12, .3), (0, -1.02, -.42), bevel=.02, **SILV); pawp(m, .24, (0, -1.09, -.62), h=.1, n=8, **PI_); pawp(m, .2, (-.33, 1.0, -.64), (PI / 2, 0, -PI / 2), h=.08, n=7, **CREAM); [ear(m, (a * .16, 1.0, -.36), .2, .24, .14, (0, a * .3, 0), **PI_) for a in (-1, 1)]
    return rod("Rod3", G3("pink"), CREAM, dict(col="pink_hi", hi="white", lo="pink"), PI_, extra=x)
def r4():
    def x(m):
        for y, a, s in ((2.15, .5, 1), (2.7, -.8, .85), (3.3, 1.9, .7), (4.1, -.3, .5)): d = V((math.sin(a), .55, math.cos(a))); p = V((0, y, 0)); m.tube([p, p + d * .22 * s, p + d * .44 * s + V((0, .06, .08))], [.08 * s, .07 * s, .06 * s], 5, **G3("coralr")); m.tube([p + d * .2 * s, p + d * .3 * s + V((.14, .1, 0)) * s], [.055 * s, .05 * s], 5, **G3("coralr"))
        with moved(m, mat((0, -1.05, -.38), (PI / 2, 0, PI))): [m.tube([(0, 0, .02), (.26 * math.sin(a), .26 * math.cos(a) , .05)], [.03, .075], 5, col="cream", hi="white", lo="pink_hi") for a in np.linspace(-1, 1, 5)]
    return rod("Rod4", G3("coralr"), dict(col="cream", hi="white", lo="path_lo"), G3("teal"), dict(col="cream", hi="white", lo="coralr_hi"), extra=x)
def r5():
    def x(m):
        m.on("Glow", material="Neon", ao=False)
        for y, a, s in ((2.0, 0, 1), (2.2, 2.2, .75), (2.15, -2.1, .7), (-1.05, PI, .9)): gem(m, .12 * s, .55 * s, (.08 * math.sin(a), y, .08 * math.cos(a)), (-.5 * math.cos(a), .75 * math.sin(a) if abs(math.cos(a)) < .99 else 0, 0) if abs(a) < 3 else (PI + .3, 0, 0), 5, col="C9A2FF", hi="FFFFFF", lo="9A6BF2")
        gem(m, .09, .3, (0, 6.62, 0), (-PI / 2, 0, 0), 5, col="C9A2FF", hi="FFFFFF", lo="9A6BF2"); m.on("Main")
    return rod("Rod5", G3("viol"), dict(col="lilac", hi="lilac_hi", lo="lilac_lo"), SILV, G3("viol"), extra=x)
def r6():
    def x(m): m.lathe([(0, 0), (.21, .02), (.25, .08), (.19, .16), (.15, .32), (.05, .4), (0, .41)], (0, -1.08, -.62), n=10, **GD); m.ball(.06, (0, -1.08, -.62), sub=1, **G3("ruby")); [m.tube([(0, 1.95 , .12), (a * .3, 1.85, .22), (a * .3, 2.1, .3), (0, 2.0, .14)], .06, 5, **G3("ruby")) for a in (-1, 1)]; m.ball(.09, (0, 1.98, .16), sub=1, **G3("ruby"))
    return rod("Rod6", G3("sun"), G3("ruby"), dict(col="gold", hi="white", lo="gold_lo"), G3("sun"), extra=x)
def r7():
    def x(m):
        m.on("Glow", material="Neon", ao=False); K = dict(col="FFF0B8", hi="FFFFFF", lo="FFD98A"); m.slab(star(.3, 5, .48), .12, (0, 6.95, -.06), (0, 0, 0), bevel=0, **K); m.slab(star(.22, 5, .48), .1, (-.34, 1.0, -.64), (PI / 2, 0, -PI / 2), bevel=0, **K)
        for y, a in ((2.2, .3), (2.9, 2), (3.4, -1.2), (4.3, .9), (5.2, -.4)): m.ball(.055, (.11 * math.sin(a), y, .11 * math.cos(a)), sub=1, **K)
        m.on("Main"); [m.tube([(.26 * math.cos(t) * (1 if a else -1), -1.1 + .05, -.3 + .26 * math.sin(t)) for t in np.linspace(-1.1, 1.1, 6)], [.02, .05, .07, .07, .05, .02], 5, **GD) for a in (1,)]
    return rod("Rod7", G3("navy"), dict(col="navy", hi="navy_hi", lo="navy_lo"), GD, G3("navy"), extra=x)

# ---------------------------------------------------------------- cat toys and shells for the island
def cattree():
    m = Model("CatTree", 97); m.box((7.4, 6.2, .8), (0, 0, 0), bevel=.24, **PI_); m.box((6.8, 5.6, .3), (0, 0, .7), bevel=.1, **CREAM)
    for x, y, h in ((-2.0, 1.0, 10.6), (2.0, .9, 6.7), (.4, -1.4, 4.0)): m.lathe([(.62, 0)] + [(.62 + (.1 if i % 2 else 0), .35 * i) for i in range(1, int((h - .9) / .35))] + [(.62, h - .9)], (x, y, .9), n=8, smooth=False, col="path", hi="path_hi", lo="path_lo")
    for x, y, z, w, d in ((-2.0, 1.0, 10.8, 4.0, 3.6), (2.0, .9, 6.9, 3.8, 3.4), (.4, -1.4, 4.1, 3.4, 3.0)): m.box((w, d, .5), (x, y, z), bevel=.18, **PI_); m.lathe([(0, .1), (min(w, d) * .42, .05), (min(w, d) * .47, .4), (min(w, d) * .38, .62), (min(w, d) * .3, .4), (0, .34)], (x, y, z + .4), n=14, **CREAM)
    with moved(m, mat((-2.3, -.7, 1.0))):
        m.box((2.9, 2.9, 2.8), (0, 0, 0), bevel=.3, **CREAM); m.lathe([(1.02, 0), (1.02, .14), (.8, .2)], (0, -1.42, 1.35), FRONT, 14, smooth=False, **PI_); m.lathe([(.84, .06), (0, .07)], (0, -1.42, 1.35), FRONT, 14, smooth=False, col="iron", hi="iron_hi", lo="iron_lo"); [ear(m, (a * .95, -.5, 2.7), 1.1, 1.1, .7, (0, a * .15, 0), inner="blossom", **PI_) for a in (-1, 1)]
    m.tube([(3.2, -.3, 6.9), (3.2, -.35, 5.2)], .06, 4, col="path"); m.ball(.45, (3.2, -.35, 4.9), sub=2, **G3("blue")); return cull(m)
def toymouse():
    m = Model("ToyMouse", 98); m.ball((.95, 1.45, .85), (0, 0, .75), sub=2, **G3("lilac")); [m.lathe([(0, -.1), (.3, -.08), (.42, .02), (.42, .12), (.26, .1), (0, .1)], (a * .52, -.75, 1.45), (PI / 2 - .3, 0, a * .2), 9, smooth=False, col="lilac_hi", hi="white", lo="pink_hi") for a in (-1, 1)]; [m.ball(.12, (a * .34, -1.26, .95), sub=1, col="iron", hi="iron_hi", lo="iron_lo") for a in (-1, 1)]; m.ball(.17, (0, -1.46, .72), sub=1, **PI_); m.tube([(0, 1.3, .6), (.3, 2.0, .35), (-.2, 2.7, .3), (.3, 3.3, .5)], [.12, .1, .08, .05], 5, **PI_); return m
def tunnel():
    m = Model("CrinkleTunnel", 99); n = 12; cols = ("pink", "cream", "blue", "cream", "pink", "cream", "blue")
    for i in range(7): x = -3.5 + i; k = G3(cols[i]) if cols[i] != "cream" else CREAM; m.lathe([(1.45, 0), (1.62, .5), (1.45, 1.0)], (x, 0, 1.5), (0, PI / 2, 0), n, smooth=False, **k)
    for x in (-3.5, 3.5): m.tube([(x, 1.5 * math.cos(t), 1.5 + 1.5 * math.sin(t)) for t in np.linspace(0, 2 * PI, 15)], .2, 6, **PI_)
    m.lathe([(1.34, 0), (1.34, 7)], (-3.5, 0, 1.5), (0, PI / 2, 0), n, col="iron", hi="iron_hi", lo="iron_lo"); L = m.L["Main"]; k = n; L["f"][-k:] = [f[::-1] for f in L["f"][-k:]]; L["c"][-k:] = [f[::-1] for f in L["c"][-k:]]; return m
def cardbox():
    m = Model("CardboardBox", 100); k = G3("card"); w, d, h, t = 4.2, 3.6, 2.6, .22
    for s in (-1, 1): m.box((w, t, h), (0, s * d / 2, 0), bevel=.05, **k); m.box((t, d, h), (s * w / 2, 0, 0), bevel=.05, **k); m.box((w * .96, t, 1.5), (0, s * (d / 2 + .02), h - .05), (s * -1.9 if s > 0 else 1.9, 0, 0), bevel=.05, **k); m.box((t, d * .96, 1.6), (s * (w / 2 + .02), 0, h - .05), (0, s * 2.0, 0), bevel=.05, **k)
    m.box((w, d, .2), (0, 0, .05), bevel=0, col="card_lo", hi="card_lo", lo="card_lo"); m.box((3.0, 2.4, .5), (0, 0, .25), bevel=.2, **PI_); pawp(m, .75, (0, -d / 2 - .1, 1.2), h=.08, n=8, col="7A4E44", hi="9A6A58", lo="5E3A3A"); return m
def wand():
    m = Model("FeatherWand", 101); m.tube([(-2, 0, .3), (0, 0, 2.4), (2.4, 0, 4.0)], [.16, .13, .09], 6, **G3("viol")); m.tube([(2.4, 0, 4.0), (2.7, 0, 3.0), (2.6, 0, 2.2)], .04, 4, col="path"); m.ball(.2, (2.6, 0, 2.15), sub=1, **GD)
    for a, k in ((-.5, PI_), (0, G3("blue")), (.5, G3("sun"))): leafy(m, (2.6, 0, 2.1), (PI, a, 0), .85, **k)
    m.box((1.2, .9, .3), (-2.05, 0, 0), bevel=.1, **PI_); return m
def seashell():
    m = Model("Seashell", 102); z = 0
    for i in range(6): r = .95 * .72 ** i; m.lathe([(0, -r * .06), (r * .55, 0), (r, r * .3), (r * .8, r * .72), (r * .5, r * .8), (0, r * .86)], (0, 0, z), n=9, col=mix(P["blossom_hi"], P["pink"], .2 * i), hi="white", lo="pink"); z += r * .55
    with moved(m, mat((0, 0, .7), (1.15, .3, .5)) @ mat((0, 0, -.9))): pass
    L = m.L["Main"]; M = mat((0, .5, .72), (1.2, 0, .4)); L["v"] = [tuple(M @ V(p)) for p in L["v"]]; return m
def starfish():
    m = Model("Starfish", 103)
    for i in range(5): a = i * 2 * PI / 5; m.tube([(0, 0, .2), (.55 * math.cos(a), .55 * math.sin(a), .2), (1.15 * math.cos(a + .1), 1.15 * math.sin(a + .1), .12)], [.34, .27, .1], 6, **G3("coralr"))
    m.ball((.42, .42, .26), (0, 0, .24), sub=1, **G3("coralr")); [m.ball(.08, (.5 * math.cos(i * 2 * PI / 5), .5 * math.sin(i * 2 * PI / 5), .46), sub=1, **CREAM) for i in range(5)]; return m
def beachball():
    m = Model("BeachBall", 104); n = 12; r = 1.5; cs = ("pink", "white", "blue", "white", "sun", "white")
    bm = {}; pr = [(r * math.cos(t), r * math.sin(t)) for t in np.linspace(-PI / 2, PI / 2, 9)]
    for s in range(6):
        b = bmesh.new(); Q = [[b.verts.new((q * math.cos(a), q * math.sin(a), r + z)) for a in np.linspace(s * PI / 3, (s + 1) * PI / 3, 3)] for q, z in pr[1:-1]]; lo_, hi_ = b.verts.new((0, 0, 0)), b.verts.new((0, 0, 2 * r))
        for A, B in zip(Q, Q[1:]): [b.faces.new([A[i], A[i + 1], B[i + 1], B[i]]) for i in range(2)]
        [b.faces.new([lo_, Q[0][i + 1], Q[0][i]]) for i in range(2)]; [b.faces.new([hi_, Q[-1][i], Q[-1][i + 1]]) for i in range(2)]; k = CREAM if cs[s] == "white" else G3(cs[s]); m.add(b, smooth=True, **k)
    m.lathe([(.22, 0), (.2, .06), (0, .07)], (0, 0, 2 * r - .02), n=8, **CREAM); return m
def lifering():
    m = Model("LifeRing", 105)
    for i in range(8): k = PI_ if i % 2 else CREAM; m.tube([(1.1 * math.cos(t), 0, 1.45 + 1.1 * math.sin(t)) for t in np.linspace(i * PI / 4, (i + 1) * PI / 4, 4)], .36, 8, **k)
    return m
def cork():
    m = Model("Bobber", 106); m.lathe([(0, -.42), (.3, -.34), (.42, 0), (.40, .02)], n=12, **CREAM); m.lathe([(.44, 0), (.44, .08)], n=12, smooth=False, **GD); m.lathe([(.40, .06), (.42, .08), (.3, .4), (.1, .5), (0, .5)], n=12, **G3("ruby")); m.lathe([(.07, .45), (.06, .95), (0, .98)], n=6, **GD); return m
MAKERS = dict(BoxCommon=b_common, BoxUncommon=b_uncommon, BoxRare=b_rare, BoxEpic=b_epic, BoxLegendary=b_legendary, BoxMythic=b_mythic, BoxCosmic=b_cosmic, BoxSecret=b_secret, BoxEternal=b_eternal, BoxDivine=b_divine,
    BedSignFrame=bedsign, DockPost=railpost, DockRail=railseg, DockLamp=raillamp, Bollard=bollard, Sailboat=sailboat, Rod1=r1, Rod2=r2, Rod3=r3, Rod4=r4, Rod5=r5, Rod6=r6, Rod7=r7,
    CatTree=cattree, ToyMouse=toymouse, CrinkleTunnel=tunnel, CardboardBox=cardbox, FeatherWand=wand, Seashell=seashell, Starfish=starfish, BeachBall=beachball, LifeRing=lifering, Bobber=cork)
if __name__ == "__main__": main("gear", MAKERS, cols=int(os.environ.get("COLS", 5)), px=int(os.environ.get("PX", 380)), views=eval(os.environ.get("VIEWS", "((-28, 22),)")))
