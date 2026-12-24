# blender -b --factory-startup -P scenes.py -- <scene> [draft] : renders out/<scene>.png. Scenes: icon, meadow, snow, cove, crystal, castle, bed
import sys, os; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); from stage import *
import stage
POUNCE = {**POUNCE, "UpperArmL": (.95, 0, .2), "UpperArmR": (.6, 0, -.2), "ForearmL": (.25, 0, 0), "ForearmR": (.4, 0, 0), "Root": (.25, 0, 0)}
STANDUP = {**STANDUP, "UpperArmL": (-.05, 0, .4), "UpperArmR": (-.35, 0, -.4), "ForearmL": (.5, 0, 0), "ForearmR": (.8, 0, 0)}
A = sys.argv[sys.argv.index("--") + 1:]; DRAFT = "draft" in A
RUN = dict(ArmL=(172, -4, 12), ArmR=(172, -4, 12), LegL=(62, 0, 25), LegR=(-42, 0, 70))
EXPO = dict(icon=-.12, castle=-.42, bed=-.35, crystal=-.3, snow=0)
LT = {"Leaves": "fffcde"}
def valley(kind="", y0=20, n=5, x=70, step=36, seed=1, scale=.72, tall=True):
    rng = random.Random(seed); K = [kind + q for q in ("CliffA", "CliffB", "CliffC", "CliffTall")]
    for i in range(n):
        for s in (-1, 1): prop(rng.choice(K[: 4 if tall else 3]), (s * (x + rng.uniform(-3, 5)), y0 + i * step, -1), -90 * s + rng.uniform(-8, 8), scale * rng.uniform(.9, 1.15))
def icon():
    ground("58b33c", "7ed04f", scale=.07); sky((.05, .36, .95), (.60, .88, 1), light=(.62, .76, 1, .85), clouds=.8, seed=2); sun(-48, 42, 3.5)
    cat("Mother_CatMeadow", (-3.0, 3.0, -2.6), 12, 17.5, {**GALLOP, "Root": (.12, 0, 0), "UpperArmL": (.62, 0, .15), "ForearmL": (.55, 0, 0), "PawFL": (.5, 0, 0), "UpperArmR": (.05, 0, -.12), "Neck": (-.15, 0, 0), "Head": (-.22, .02, .09)}, "angry", "MouthSnarl", ground=False)
    kid((2.9, -6.6, .2), 10, .92, RUN, "scared", lean=10, tilt=4, head=(-6, 0, -4))
    prop("CardboardBox", (2.75, -7.9, 5.45), 14, .66, rot=(6, -6, 14)); cat("CloverKitten", (2.75, -7.7, 6.0), 4, 3.6, "Sit", "open", "MouthOpen", ground=True)
    for x, y, r in ((4.9, -4.6, .5), (5.8, -3.6, .75), (4.0, -3.4, .6)): puff((x, y, .5), r, seed=int(x * 9))
    prop("OakMid", (17, 26, 0), 40, 1.3, LT); prop("BlossomBig", (-22, 34, 0), 10, 1.2); prop("FarHillA", (-30, 120, -4), 0, .8); prop("CliffB", (42, 70, -2), -40, .7); prop("CliffA", (-44, 64, -2), 40, .7)
    prop("Tulips", (-5.6, -7.2, 0), 20, .6); prop("FlowersPink", (6.6, -8.0, 0), 0, .5); prop("FlowersWhite", (-3.2, -9.2, 0), 50, .45); scatter(["FlowersBlue", "FlowersYellow", "GrassTuftA", "FlowersWhite"], 26, (-20, 22, 6, 40), 3)
    camera((1.0, -19.2, 3.6), (.05, 0, 6.6), 36.5, roll=-4); lamp((-3, -16, 5), 1500, (1, .93, .85), 6, to=(1, -4, 5)); return 1024, 1024
def meadow():
    ground("58b33c", "86d655", scale=.06); sky((.06, .38, .95), (.62, .88, 1), light=(.62, .76, 1, .85), clouds=.8, seed=5); sun(-42, 40, 3.5)
    patch([(-5, -30), (6, -30), (5, 0), (9, 25), (4, 60), (12, 110), (2, 110), (-6, 60), (-1, 25), (-6, 0)], "ecd9bd"); valley(y0=36, x=66, n=6)
    cat("Mother_CatMeadow", (-2.0, 9.5, -.5), 6, 18.5, {**GALLOP, "Head": (-.2, 0, .05), "UpperArmL": (1.25, 0, 0)}, "angry", "MouthSnarl")
    kid((3.6, -4.2, .7), 10, 1, RUN, "scared", lean=12, tilt=4); prop("BoxLegendary", (3.35, -5.6, 6.35), 12, .95, rot=(6, -5, 12))
    kid((-8.2, -2.0, .6), -12, .97, {**RUN, "LegL": (-40, 0, 60), "LegR": (58, 0, 20)}, "scared", shirt="ff6fa8", pants="6b4a9c", hair="f0b34a", skin="ffd3ad", lean=10); prop("BoxCommon", (-8.45, -3.3, 6.1), -10, .92, rot=(5, 6, -12))
    cat("ButtercupKitten", (9.6, -6.6, 0), 14, 3.3, GALLOP, "happy", "MouthOpen"); cat("CloverKitten", (-13.4, -4.8, 0), -20, 3.2, GATHER, "wide", "MouthOpen"); cat("MonarchCat", (15.5, 1.0, 0), 22, 4.6, POUNCE, "open", "MouthOpen", ground=False)
    prop("OakBig", (-25, 24, 0), 0, 1.1, LT); prop("BlossomBig", (25, 22, 0), 70, 1.1); prop("OakMid", (33, 34, 0), 20, 1.3, LT); prop("Windmill", (-36, 66, 0), 20, 1); prop("RuinArch", (10, 70, 0), 5, 1.0); prop("Pine", (-34, 44, 0), 0, 2); prop("CatHouse", (22, 42, 0), -25, 1)
    prop("FenceRail", (-19, 10, 0), 25); prop("LampPost", (12.5, 18, 0)); scatter(["FlowersBlue", "FlowersYellow", "FlowersPink", "FlowersWhite", "GrassTuftA", "GrassTuftB", "Tulips", "Mushrooms", "BushRound", "Lupine"], 90, (-34, 34, -6, 60), 2, avoid=[(0, y, 9) for y in range(-10, 70, 8)] + [(-8, -3, 6), (12, -4, 7), (-13, -4, 4)])
    for x, y, r in ((5.6, -1.6, .8), (7, -.6, 1), (-6.4, .4, .8), (-9.6, 1, .9), (-5, 9, 2), (4, 11, 2.2)): puff((x, y, .5), r, seed=int(x * 9))
    camera((1.6, -23, 4.2), (.9, 0, 6.2), 25, roll=-3); lamp((0, -18, 14), 1800, (1, .93, .85), 8, to=(0, 6, 8)); return 1920, 1080
def snow():
    ground("8fb2ea", "aecbf5", scale=.05, rough=.6); sky((.05, .22, .80), (1.0, .72, .62), light=(.52, .62, 1, .75), clouds=.7, seed=8); sun(-50, 26, 2.7, (1, .80, .60)); valley("Snow_", 38, 5, 64)
    prop("Igloo", (-17, 14, 0), -25, 1.0); prop("SnowCat", (15, 13, 0), 20, 1.25); prop("PineSnowBig", (-31, 26, 0)); prop("PineSnowBig", (28, 28, 0), 60); prop("PineSnowMid", (35, 16, 0)); prop("PineSnowMid", (-34, 12, 0), 20); prop("WinterTree", (4, 48, 0), 0, 1); prop("SnowLantern", (6.5, 17, 0), 0, .9); prop("IceCluster", (24, 8, 0), 30); prop("PineSnowSmall", (-24, 5, 0))
    for x, y, s in ((-9.5, -1.6, .75), (10.5, -.8, .78)): prop("SnowMound", (x, y, 0), 10, s)
    cat("SnowballCat", (-9.8, 1.2, .8), 38, 5.0, {**STANDUP, "UpperArmL": (.35, 0, .45)}, "happy", "MouthOpen"); cat("AuroraCat", (-4.4, -5.2, .9), 62, 5.6, POUNCE, "open", "MouthOpen", ground=False); cat("SapphireCat", (10.2, 1.6, .8), -40, 5.4, {**STANDUP, "UpperArmR": (.35, 0, -.45)}, "open", "MouthOpen"); cat("AlpineCat", (5.4, -5.2, 0), -52, 4.8, GALLOP, "wide", "MouthOpen"); cat("BlizzardShadow", (1.2, 5.2, 0), 4, 6.4, "Sit", "open"); cat("ArcticLynx", (-15.4, -3.4, 0), 36, 5.2, "Sit", "happy", "MouthOpen"); cat("FrostCat", (15.6, -3.4, 0), -34, 5.0, "Sit", "happy", "MouthOpen"); cat("CrystalSnowCat", (5.6, 9.5, 0), -14, 5.2, TROT, "happy", "MouthOpen"); cat("IcicleCat", (-4.8, 10, 0), 16, 5.0, STANDUP, "happy", "MouthOpen")
    sm = flat("ffffff", .7, .1); rng = random.Random(3)
    for p, r in (((-6.0, -1.5, 6.6), .62), ((-1.4, -1.0, 8.4), .5), ((7.0, -1.8, 6.4), .62), ((3.0, -1.0, 8.8), .5), ((.5, -7.6, 1.7), .5), ((-12.6, -.2, 6.4), .55), ((13.2, 0, 6.8), .55)): solid(ball(r, 3), "snowball", sm, p); [solid(ball(r * .16, 2), "s", sm, V(p) + V([rng.uniform(-1.7, 1.7) * r for _ in range(3)])) for _ in range(9)]
    puff((8.6, -4.0, .6), .8, 9, 5); [solid(ball(rng.uniform(.05, .13), 2), "f", sm, (rng.uniform(-22, 22), rng.uniform(-14, 25), rng.uniform(.5, 17))) for _ in range(230)]
    camera((0, -23, 5.0), (0, 0, 5.0), 28, roll=2); lamp((0, -20, 13), 1500, (1, .92, .85), 8, to=(0, 2, 4)); return 1920, 1080
def cove():
    sky((.04, .40, .95), (.66, .90, 1), light=(.62, .78, 1, .85), clouds=.85, seed=11); sun(-38, 40, 3.6)
    bm = bmesh.new(); bmesh.ops.create_grid(bm, x_segments=420, y_segments=420, size=260); rng = np.random.default_rng(4); w = [(rng.uniform(.05, .5), rng.uniform(0, 6.28), rng.uniform(0, 6.28)) for _ in range(14)]
    for v in bm.verts: v.co.z = sum(.075 / k ** .8 * math.sin(k * (v.co.x * math.cos(a) + v.co.y * math.sin(a)) + p) for k, a, p in w)
    m = flat("22b8dc", .08); solid(bm, "sea", m, (0, 160, 0)); next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED").inputs["Specular IOR Level"].default_value = .5
    prop("RideWave", (1, 22, -2.2), 8, 1.0); B = V((.6, 3.5, 5.4)); b = prop("Sailboat", (0, 0, 0)); H = bpy.data.objects.new("boat", None); bpy.context.scene.collection.objects.link(H)
    for o in b: mw = o.matrix_world.copy(); o.parent = H; o.matrix_world = mw
    deck = dict(json.load(open(os.path.join(MAP, "gear.json")))["Sailboat"]); print("BOAT", deck)
    # both stand on the boat like in the game: the kid on the deck beside the boom, the cat on its cushion at the stern (heights from gear.py)
    k = kid((-1.15, -.95, 1.17), 222, .92, dict(ArmL=(70, 4, 25), ArmR=(150, 40, 10), LegL=(6, 8, 0), LegR=(-6, 8, 0)), "happy", head=(4, 0, 6)); k.parent = H; c1 = cat("SeafoamCat", (-.55, -6.1, 2.22), 226, 4.1, "Sit", "happy", "MouthOpen"); c1.parent = H
    H.rotation_euler = (D(12), D(-10), D(127)); H.location = B
    FS = 2.6
    F = [("Clownfish", -10.0, -6, 5.2, 1.5, 0), ("RainbowTrout", -14, 2, 9.5, 1.5, 0), ("GoldenKoi", 9.6, -6, 5.4, 1.6, 180), ("Angelfish", 13.8, 0, 9.6, 1.5, 180), ("Pufferfish", -15.5, -3, 3.6, 1.4, 0), ("YellowTang", -6.4, -9, 2.8, 1.1, 0), ("Clownfish", 6.0, -9, 2.6, 1.0, 180)]
    for n, x, y, z, s, yw in F:
        if n in stage.INDEX: prop(n, (x, y, z), scale=s * FS / max(json.load(open(os.path.join(MAP, "fish.json")))[n]["Main"]["size"]), rot=(rng.uniform(15, 40), 0, yw + 60), center=True)
    wf = flat("ffffff", .5, .25); r2 = random.Random(2)
    for i in range(150): a = r2.uniform(0, 6.28); q = r2.uniform(2, 15); solid(ball(r2.uniform(.04, .17), 2), "d", wf, (1 + q * math.cos(a), 1 + .5 * q * math.sin(a), abs(r2.gauss(1.2, 2.2))))
    for x, y, r in ((-3, 5, 1.6), (6, 6, 1.8), (1, 4, 1.7), (10, 8, 1.3), (-8, 8, 1.4), (3, 8, 2.0)): puff((x, y, .4), r, 12, int(x + 9))
    prop("CatArch", (-62, 120, -1), 25, .8); prop("Lighthouse", (52, 96, 2), 0, 1.15); prop("CoveShop", (36, 80, 1), -20, 1.0)
    im = solid(ball(1, 4), "isle", flat("f6dfae", .9), (44, 100, -3), sc=(42, 24, 6)); solid(ball(1, 4), "isle2", flat("78c850", .9), (46, 104, -2), sc=(33, 18, 7))
    for x, y, s in ((24, 84, 1.3), (64, 92, 1.5), (72, 100, 1.2), (30, 96, 1.4)): prop("PalmBeach", (x, y, 1.5), x * 7, s)
    camera((0, -25, 5.4), (0, 0, 8.4), 26, roll=3); lamp((0, -22, 16), 2400, (1, .94, .86), 9, to=(2, 2, 9)); return 1920, 1080
def crystal():
    ground("7f68cf", "a58bea", scale=.06); sky((.05, .03, .26), (.56, .30, .80), light=(.62, .52, 1, .85), clouds=.18, seed=3); stars(420, cam=(0, -25, 5)); sun(-35, 45, 2.4, (.92, .85, 1)); valley("Crystal_", 38, 5, 62)
    for n, x, y, s, r in (("CrystalBigPink", -20, 13, 1.1, 10), ("CrystalBigBlue", 21, 14, 1.15, 50), ("CrystalMidBlue", -28, 5, 1.1, 0), ("CrystalMidPink", 28, 4, 1.1, 80), ("CrystalSmallPink", -13.5, 2.5, 1.2, 30), ("CrystalSmallBlue", 14.5, 2.5, 1.2, 0), ("MushroomGiantPink", -36, 24, 1.2, 0), ("MushroomGiantViolet", 37, 26, 1.3, 0), ("MagicTree", -25, 34, 1.5, 0), ("MagicTreeTeal", 27, 34, 1.6, 0), ("CrystalArch", 0, 44, 1.15, 0), ("CrystalLantern", -8.5, 14, .9, 0), ("CrystalLantern", 9.5, 14, .9, 0)): prop(n, (x, y, 0), r, s, glow=3)
    prop("BoxSecret", (0, 0, .9), 0, 1.35, rot=(0, 0, 8), glow=2.2); lamp((0, .5, 7.5), 2400, (1, .62, .95), 1); lamp((0, -3.5, .8), 260, (1, .6, .95), .8)
    for i in range(12): a = i / 12 * 6.28; star((6.2 * math.cos(a), 2.4 * math.sin(a), 8.7 + 1.1 * math.sin(a * 2 + 1)), .35 + .22 * (i % 3), ("fff0a0", "ffb0e6", "a8d8ff")[i % 3], .35, rot=(90, i * 24, 0))
    kid((-6.0, -2.4, 0), 50, 1, dict(ArmL=(120, 25, 40), ArmR=(120, 25, 40), LegL=(10, 5, 0), LegR=(-10, 5, 10)), "wow", lean=-6)
    cat("VoidGeodeCat", (6.6, -1.8, 0), -40, 5.4, "Sit", "open"); cat("AmethystCat", (11.6, -4.0, 0), -36, 4.4, TROT, "wide"); cat("DiamondCat", (-11.2, -3.8, 0), 40, 4.5, "Sit", "wide", "MouthOpen"); cat("EverprismCat", (5.3, 8.5, 0), -10, 6.4, "Stand", "open"); cat("OpalCat", (-4.6, 8.6, 0), 15, 5.2, STANDUP, "happy", "MouthOpen"); cat("RubyCat", (16.6, -2.4, 0), -40, 4.2, "Lie", "half"); cat("EmeraldCat", (-16.4, -2.2, 0), 35, 4.2, POUNCE, "open", "MouthOpen")
    scatter(["CrystalGrass", "GlowFlowers", "CurlFern", "MushroomTiny", "CrystalSmallPink", "CrystalSmallBlue"], 60, (-34, 34, -7, 36), 5, (.7, 1.1), avoid=[(0, 0, 9), (-11, -3, 4), (12, -3, 6), (-16, -2, 4)] + [(0, y, 5) for y in range(5, 40, 5)])
    camera((0, -23.5, 4.8), (0, 0, 5.4), 27, roll=-2); lamp((-6, -20, 12), 1100, (.92, .85, 1), 8, to=(0, 0, 3)); return 1920, 1080
def castle():
    ground("d9cdea", "e8dff4", scale=.1, rough=.45); sky((.20, .22, .80), (1.0, .66, .62), light=(.78, .68, .95, .72), clouds=.85, seed=14); sun(-40, 34, 3.2, (1, .82, .62))
    for i in range(-6, 7):
        for j in range(-3, 9):
            if (i + j) % 2: patch([(i * 6 - 3, j * 6 - 3), (i * 6 + 3, j * 6 - 3), (i * 6 + 3, j * 6 + 3), (i * 6 - 3, j * 6 + 3)], "c6b4e2", .01)
    patch([(-4.4, -30), (4.4, -30), (4.4, 26), (-4.4, 26)], "f0c24e", .04); patch([(-3.7, -30), (3.7, -30), (3.7, 26), (-3.7, 26)], "d8285f", .06)
    prop("CatThrone", (0, 17, 0), 0, .92); prop("CastleKeepFar", (0, 92, 0), 0, 1)
    for s in (-1, 1): prop("CastleTower", (s * 40, 50, 0), 0, .85); prop("CastleWallA", (s * 46, 18, 0), -90 * s, 1); prop("RoyalFountain", (s * 21, 15, 0), 0, .72); prop("RoyalBanner", (s * 10.5, 12, 0), 0, 1); prop("RoyalLamp", (s * 16.5, 9, 0), 0, .9); prop("RoseBush", (s * 13.5, 6, 0), 0, 1); prop("RoyalUrn", (s * 28, 6, 0)); prop("HedgeCat", (s * 33, 12, 0), -20 * s, 1.3)
    cat("MidnightKing", (0, 13.3, 6.49), 18, 6.6, "Sit", "open", turn=(0, .28, 0)); cat("TimelessEmpress", (-5.9, 4.2, 0), 18, 6.4, "Sit", "open"); cat("CelestialSovereign", (5.9, 4.2, 0), -18, 6.4, "Sit", "open")
    cat("KnightCat", (-9.4, -1.8, 0), 32, 5.0, STANDUP, "open", "MouthOpen"); cat("GoldenLionCat", (9.8, -1.6, 0), -30, 5.2, TROT, "happy", "MouthOpen"); cat("DuchessCat", (-14.8, -3.0, 0), 34, 4.8, "Sit", "happy"); cat("RoyalPersian", (15.2, -3.2, 0), -30, 4.6, "Paws", "half"); cat("RoyalRoseCat", (-4.3, -7.2, 0), 26, 4.0, GATHER, "happy", "MouthOpen"); cat("QueenCelestia", (4.6, -6.6, 0), -24, 4.4, "Sit", "open", "MouthOpen")
    confetti((0, 2, 10), (22, 12, 8), 260, 3); lamp((0, 4, 14), 900, (1, .85, .55), 2)
    camera((0, -24, 5.6), (0, 0, 6.2), 27); lamp((0, -20, 14), 1700, (1, .92, .86), 8, to=(0, 4, 4)); return 1920, 1080
def bed():
    ground("58b33c", "86d655", scale=.06); sky((.06, .38, .95), (.62, .88, 1), light=(.66, .76, 1, .85), clouds=.8, seed=21); sun(-44, 42, 3.4); valley(y0=36, x=64, n=6)
    pink, cream = flat("ea5f9d", .95), flat("fff1e4", .95); rr = 13.5
    solid(cyl(rr, 1.5, 64, .4), "mat", cream, (0, 3, .75), sc=(1, .72, 1))
    for i in range(34):
        a = (i + .5) / 34 * 2 * math.pi; f = math.sin(a) < -.35; solid(ball(1, 4), "bol", pink if i % 2 else flat("f488b5", .95), (rr * math.cos(a), 3 + rr * .74 * math.sin(a), 1.5 if f else 2.3), (0, 0, math.degrees(a)), (1.75, 1.75, 1.7 if f else 2.9))
    for s in (-1, 1): e = cyl(2.6, 1.2, 3, .3); o = solid(e, "ear", pink, (s * 8.2, 11.6, 6.3), (90, 0, 0), (1.1, 1.5, 1), smooth=False); e = cyl(1.6, 1.2, 3, .2); solid(e, "earin", flat("ffd3e4"), (s * 8.2, 11.1, 6.0), (90, 0, 0), (1.1, 1.5, 1), smooth=False)
    kid((0, 4.0, 2.4), 0, 1.15, dict(ArmL=(70, 38, 15), ArmR=(70, 38, 15), LegL=(86, 14, 0), LegR=(86, 14, 0)), "happy", head=(-4, 0, 0))
    C = [("MidnightKing", -5.3, 5.8, 1.5, 12, 6.0, "Sit", "open", None), ("TimelessEmpress", 5.4, 5.8, 1.5, -12, 6.2, "Sit", "open", None), ("HoneybeeCat", -9.2, 2.6, 1.5, 24, 4.4, "Sit", "happy", "MouthOpen"), ("AuroraCat", 9.4, 2.6, 1.5, -24, 4.6, "Sit", "open", None), ("CoralCat", -6.2, .4, 1.5, 22, 3.9, "Paws", "happy", None), ("RubyCat", 6.4, .4, 1.5, -22, 3.9, "Paws", "open", None), ("CloverKitten", 0, .6, 1.5, 4, 3.0, "Sit", "open", "MouthOpen"), ("SunstoneCat", -9.6, 9.0, 1.5, 15, 5.2, "Stand", "open", None), ("CosmicCrystalCat", 9.8, 9.0, 1.5, -15, 5.2, "Stand", "open", None), ("EverprismCat", -2.9, 10.4, 1.5, 8, 5.6, "Stand", "open", None), ("DuchessCat", 3.2, 10.4, 1.5, -8, 5.4, "Stand", "happy", "MouthOpen"), ("FrostCat", -6.5, 11.5, 1.5, 8, 5.4, "Stand", "open", None), ("GoldenLionCat", 6.8, 11.5, 1.5, -8, 5.8, "Stand", "happy", "MouthOpen"), ("AmethystCat", -11.4, 6.6, 1.5, 24, 4.8, "Sit", "open", None), ("FernCat", 11.6, 6.4, 1.5, -24, 4.6, "Sit", "open", "MouthOpen"), ("PearlCat", 0, -2.2, 1.5, 3, 3.0, "Paws", "happy", None), ("DaisyKitten", -2.9, -1.3, 1.5, 14, 2.9, "Loaf", "closed", None), ("ButtercupKitten", 3.0, -1.4, 1.5, -10, 2.9, "Sit", "happy", "MouthOpen"), ("PharaohCat", -13.4, -5.4, 0, 28, 4.8, "Sit", "open", None), ("KelpCat", 13.6, -5.2, 0, -28, 4.5, TROT, "happy", "MouthOpen")]
    for c, x, y, z, yw, h, p, e, m in C: cat(c, (x, y, z), yw, h * (1.28 if z else 1.1), p, e, m)
    [heart((x, y, z), r, c, (90, t, 0)) for x, y, z, r, c, t in ((-3.4, 3, 9.8, .8, "ff5f9a", 14), (3.2, 3, 10.6, .65, "ff86b4", -12), (.2, 3, 11.9, .95, "ff4f8d", 4), (-7.6, 4, 10.6, .5, "ff9cc4", -10), (7.8, 4, 11, .55, "ff6fa8", 16))]
    prop("OakBig", (-27, 24, 0), 0, 1.15, LT); prop("BlossomBig", (27, 22, 0), 70, 1.15); prop("Windmill", (30, 60, 0), -20, 1); prop("LampPost", (-17.5, 6, 0)); prop("LampPost", (17.5, 6, 0)); scatter(["FlowersBlue", "FlowersYellow", "FlowersPink", "FlowersWhite", "GrassTuftA", "Tulips", "BushRound"], 60, (-34, 34, -9, 40), 4, avoid=[(0, 3, 18), (-15, -5, 5), (15, -5, 5), (-9, -8, 5), (9, -8, 5), (0, -9, 7)])
    camera((0, -21.5, 9.4), (0, 0, 5.1), 28); lamp((0, -20, 16), 1900, (1, .93, .87), 9, to=(0, 3, 4)); return 1920, 1080
if __name__ == "__main__":
    for n in [a for a in A if a in globals() and a != "draft"]:
        reset(); w, h = globals()[n](); s = .5 if DRAFT else 1; render(os.path.join(HERE, "out", n + ("_draft" if DRAFT else "") + ".png"), int(w * s), int(h * s), 40 if DRAFT else 256, EXPO.get(n, -.3))
