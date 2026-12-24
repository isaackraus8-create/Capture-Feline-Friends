# Solves only the sitting pose: blender -b -P sit.py -- [--sheet] <Id> ... ; writes the "Sit=" part of the model attribute Rest to out/sit_<Id>.txt (rest.py solves the other poses).
# The sitting pose (owner's reference photo 2026-12-22): back sloped and rounded, front legs straight down under the
# shoulders, haunches folded with the hind feet flat on the ground just behind and outside the front paws, tail on the ground.
import os, sys, json, math, numpy as np; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import rest as r
R, euler = r.R, r.euler
SPEC = dict(r=(1.15,.95,1.35), s=(-.24,-.38,-.10), c=(-.26,-.42,-.10), th=(1.45,1.05,1.95), sh=(-.45,-1.05,.2), hk=(1.42,1.15,1.65), sp=(.34,.15,.60), ft=(.22,.05,.45),
            ua=(-.28,-.62,.02), fa=(.06,-.05,.22), ay=(-.02,-.12,.12), nk=(-.10,-.35,.12), ts=(.55,.25,1.1), tc=(.50,.25,.75), t1=(-.35,-1.2,.5), t2=(0,-.4,.4), t3=(.06,-.15,.35))
def pose(m, x, tip):
    o = {"Root": (x["r"],0,0), "Spine": (x["s"],0,0), "Chest": (x["c"],0,0)}; hips = R(x["r"]); up = x["r"]+x["s"]+x["c"]; chest = R(up)
    for S, k in (("L",1),("R",-1)):
        par = hips
        for b, p, y in (("Thigh",x["th"],x["sp"]),("Shin",x["sh"],x["sp"]),("Hock",x["hk"],x["ft"]),("PawB",0,x["ft"])):
            w = R(p, y*k); o[b+S] = euler(par.T @ w); par = w
        par = chest
        for b, p, y in (("UpperArm",x["ua"],x["ay"]),("Forearm",x["fa"],x["ay"]),("PawF",0,0)):
            w = R(p, y*k); o[b+S] = euler(par.T @ w); par = w
    o["Neck"] = (-up+x["nk"],0,0); o["Head"] = (-x["nk"],0,0); r.tail(o, m, hips, x, tip); return o
def at(m, M, n): return M[n][0] @ m.P[n] + M[n][1]
def cost(m, x, tip, detail=False):
    q, n, M = m.bend(pose(m, x, tip)); sk = m.sink(q, n); u = m.ln/10.4
    c = sum(r.WT.get(a,1)*(2.2*e.mean()+.35*e.max())*(.45 if b=="Trunk" else 1) for (a,b),e in sk.items())
    L = m.low; g = np.sort(q[:,1])[4]; fr, hd, hp, tl = L(q,"PawF"), L(q,"PawB"), L(q,"Hips","Thigh"), L(q,"Tail")
    heel = at(m,M,"HockL")[1]-g; pf, pb, sh, th = (at(m,M,k) for k in ("PawFL","PawBL","UpperArmL","ThighL"))
    slope = math.atan2(sh[1]-th[1], th[2]-sh[2]); behind = (pb[2]-pf[2])/u; out = (abs(pb[0])-abs(pf[0]))/u
    c += 1.8*(abs(fr-g)+abs(hd-g))/u + 2.4*abs(hp-g)/u + .35*max(0,tl-g-.1)/u + 1.2*max(0,g-tl)/u + .5*max(0,heel/u-1.5)
    c += 14*(slope-.96)**2 + .35*(behind-1.3)**2 + .8*max(0,1.3-out)**2 + .5*max(0,out-2.4)**2
    c += .10*sum(((x[k]-s)/max(b-a,1e-6))**2 for k,(s,a,b) in SPEC.items())
    return (c, sk, dict(front=fr-g,hind=hd-g,rump=hp-g,tail=tl-g,heel=heel,slope=math.degrees(slope),behind=behind,out=out)) if detail else c
STARTS = ({}, dict(r=1.05, ua=-.5, fa=.12), dict(r=1.0, s=-.15, c=-.15, ua=-.45, th=1.6), dict(r=1.3, s=-.36, c=-.40, ua=-.4))
def solve(m, tip):
    res = []
    for st in STARTS:
        x = {k:v[0] for k,v in SPEC.items()}; x.update(st); res.append(climb(m, x, tip, 4))
    return climb(m, min(res, key=lambda t: t[0])[1], tip, 7)[1]
def climb(m, x, tip, rounds):
    best = cost(m,x,tip); h = {k:(v[2]-v[1])*.22 for k,v in SPEC.items()}
    for _ in range(rounds):
        for k in x:
            for d in (1,-1):
                y = dict(x); y[k] = min(max(x[k]+d*h[k],SPEC[k][1]),SPEC[k][2]); c = cost(m,y,tip) if y[k]!=x[k] else best
                if c < best-1e-5: best, x = c, y; h[k] *= 1.25; break
            else: h[k] *= .5
    return best, x
if __name__ == "__main__":
    for cid in r.IDS:
        try:
            m = r.Mesh(cid); r.kitten(cid) and SPEC.update({**r.KIT, "r": (1.0, .80, 1.15), "sp": (.18, .06, .32), "ft": (.16, .03, .30)}); tip = json.load(open(os.path.join(r.HERE, "out", cid + ".json"))).get("tailtip", .6); x = solve(m, tip); o = pose(m, x, tip); c, sk, g = cost(m, x, tip, True)
            q, _, _ = m.bend(o, m.v, None, m.w); y = np.sort(q[:, 1]); low = y[min(12, len(y) - 1)]
            open(os.path.join(r.HERE, "out", "sit_%s.txt" % cid), "w").write("Sit=%.4f;%s" % (-low / m.ln, ";".join("%s:%.3f,%.3f,%.3f" % (b, *o[b]) for b in m.order if b in o and max(map(abs, o[b])) > .0005)))
            print("SIT", cid, "c%.2f" % c, " ".join("%s %.2f" % u for u in g.items()), flush=True)
            if r.SHEET: m.last = {"Sit": (o, low)}; r.sheet(cid, m)
        except Exception: import traceback; print("SITFAIL", cid); traceback.print_exc()
