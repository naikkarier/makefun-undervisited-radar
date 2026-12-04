import json, math, os, statistics as st
log, exp, med = math.log, math.exp, st.median
W = [1 / math.log2(i + 1) for i in range(1, 11)]
S14 = sum(exp(0.14 * t) for t in range(1, 31))

def sig(x):
    return 1 / (1 + exp(-max(-30, min(30, x))))

def fit(vals, idx=None):
    ys = [log(v + 3) for v in vals]
    n = len(ys)
    xs = idx if idx is not None else list(range(n))
    if n < 2:
        return 0.0, (log(vals[0] + 3) if vals else 0.0)
    mx = sum(xs) / n
    my = sum(ys) / n
    den = sum((x - mx) ** 2 for x in xs)
    sl = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / den if den else 0.0
    return sl, my - sl * mx

def rfit(act):
    sl, ic = fit(act)
    keep = list(range(len(act)))
    for thr in (0.85, 0.6):
        nk = [i for i in keep if log(act[i] + 3) - (ic + sl * i) <= thr]
        if len(nk) >= 4 and len(nk) < len(keep):
            keep = nk
            sl, ic = fit([act[i] for i in keep], keep)
    tr = any(i not in keep for i in range(len(act) - 3, len(act)))
    return sl, max(exp(ic + sl * (len(act) - 1)) - 3, 0.0), tr

def dspk(act):
    m = len(act)
    if m >= 6:
        s0 = m - 6
        pk = max(act[s0:])
        pi = s0 + act[s0:].index(pk)
        if pi >= 3 and pk > 4 * max(med(act[:pi][-5:]), 1) and (pi == m - 1 or act[-1] < pk * 0.62):
            return act[:pi], True
    return act, False

def proj(L, g0, drift, dec):
    fut = cum = 0.0
    ex = g0 - drift
    for t in range(30):
        cum += drift + ex * dec ** t
        fut += min(max(L, 0.0) * exp(cum), 30000)
    return fut

def active(g):
    d = g["daily_visits"]
    return d[len(d) - min(g["days_since_release"], len(d)):]

def pred(games):
    inelig = [g for g in games if g["visits"] >= 25000]
    drift = med([fit(g["daily_visits"])[0] for g in inelig]) if inelig else 0.0
    grow = tot = 0
    for g in games:
        if g["visits"] < 25000 and len(active(g)) >= 7:
            tot += 1
            grow += rfit(dspk(active(g))[0])[0] > 0.08
    weekx = drift + 0.13 * (grow / max(tot, 1) - 0.2)
    wm = max(0.2, min(1.8, 1 + 22 * weekx))
    cs = []
    for g in games:
        if g["visits"] >= 25000:
            continue
        age = g["days_since_release"]
        act = active(g)
        favr = max(g["favorites"] / max(g["visits"], 1), 0.002)
        stay = max(-1.3, min(1.3, 0.55 * log(favr / 0.05) + 0.45 * log(max(g["avg_session_min"], 0.5) / 13)))
        pp = lambda fut: sig(log(max(g["visits"] + fut, 1) / 100000) / 0.44)
        dlo = max(0.6, 0.9 - 0.1 * max(0.0, -stay))
        if len(act) >= 6:
            ds, spk = dspk(act)
            s14, L, tr = rfit(ds)
            gap = len(act) - len(ds)
            if gap:
                L *= exp(max(min(s14, 0.2), -0.05) * gap)
            s7 = rfit(ds[-7:])[0] if len(ds) >= 5 else s14
            cons = max(0.0, min(1.3, s7 / max(s14, 0.02))) if s14 > 0.02 else 0.5
            w7 = 0.3 if s7 >= s14 - 0.08 else 0.75
            g0 = max(-0.08, min(0.32, (w7 * s7 + (1 - w7) * s14) * 0.96))
            if not spk and not tr:
                L = exp(0.65 * log(max(L, 1)) + 0.35 * log(max(med(act[-3:]), 1)))
            qd = sig(-0.6 + 3.0 * stay + 60 * weekx + (cons - 0.8))
            fh = proj(L, g0, drift, 0.97)
            fl = proj(L, g0, drift, dlo)
            if spk:
                exc = max(act[-1] - L, 0) * 1.4
                fh += exc
                fl += exc
            p = qd * pp(fh) + (1 - qd) * pp(fl)
            if abs(g0) < 0.05 and L > 50 and age >= 7:
                weekf = max(0.0, min(1.0, (weekx + 0.02) / 0.045))
                reach = sig(log(max(L * S14 / max(100000 - g["visits"], 1), 1e-9)) / 0.5)
                ps = 0.1 * weekf * max(0.15, min(1.5, 0.6 + 0.45 * stay)) * reach
                p = 1 - (1 - p) * (1 - min(ps, 0.3))
        else:
            sy, ic = fit(act) if len(act) >= 2 else (0.0, 0.0)
            flvl = exp(ic + sy * (len(act) - 1)) - 3 if len(act) >= 2 else (act[-1] if act else 0)
            L = max(0.55 * max(flvl, 0) + 0.45 * (sum(act[-3:]) / len(act[-3:]) if act else 0), 0)
            minlvl = min(act[-3:]) if act else 0
            shr = (len(act) - 1) / (len(act) + 3)
            prior = 0.11 * wm
            ghi = prior + shr * (sy - prior) if len(act) >= 2 else prior
            if minlvl > 550 and stay > -0.2:
                ghi = max(ghi, prior * 0.75)
            sus = min(1.2, max(0.0, log(max(minlvl, 1) / 550)))
            q = sig(-1.8 + 1.8 * stay + 1.4 * sy * shr + 0.35 * log(max(L, 1) / 500) + 55 * weekx + 0.6 * sus)
            p = q * pp(proj(L, ghi, drift, 0.97)) + (1 - q) * pp(proj(L, -0.04, drift, dlo))
            if L > 1700:
                p *= 0.15
        cs.append((p, g["id"]))
    cs.sort(key=lambda x: -x[0])
    ps = [c[0] for c in cs]
    pts = [(-0.04, 0.1), (-0.02, 0.4), (-0.012, 2.0), (-0.004, 3.2), (0.0, 5.5), (0.01, 8.0), (0.026, 14.0), (0.045, 15.0)]
    tw = 15.0
    if weekx <= pts[0][0]:
        tw = pts[0][1]
    else:
        for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
            if weekx <= x1:
                tw = y0 + (y1 - y0) * (weekx - x0) / (x1 - x0)
                break
    lam = max(0.35 * sum(ps) + 0.65 * tw, 0.01)
    dist = [exp(-lam)]
    for k in range(1, 25):
        dist.append(dist[-1] * lam / k)
    ssum = sum(dist)
    dist = [x / ssum for x in dist]
    bestk, bestv, cumw = 0, dist[0], 0.0
    for k in range(1, 11):
        if k > len(ps):
            break
        cumw += ps[k - 1] * W[k - 1]
        ed = sum(pt * sum(W[:max(k, min(t, 10))]) for t, pt in enumerate(dist))
        v = cumw / max(ed, 1e-9)
        if v > bestv + 1e-9:
            bestv, bestk = v, k
    if drift < -0.016 and (not ps or ps[0] < 0.7):
        bestk = 0
    return [c[1] for c in cs[:bestk]]

def main():
    indir = os.getenv("MAKEFUN_INPUT_DIR", "/input")
    outdir = os.getenv("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(outdir, exist_ok=True)
    for name in sorted(os.listdir(indir)):
        if not name.endswith(".in"):
            continue
        try:
            with open(os.path.join(indir, name), encoding="utf-8") as f:
                ranked = pred(json.load(f)["games"])
        except Exception:
            ranked = []
        out = os.path.join(outdir, name[:-3] + ".out")
        with open(out, "w", encoding="utf-8") as f:
            f.write(json.dumps({"ranked": ranked}))
        os.chmod(out, 0o644)

if __name__ == "__main__":
    main()
