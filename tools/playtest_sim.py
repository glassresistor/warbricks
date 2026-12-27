#!/usr/bin/env python3
"""WARBRICK balance simulator — rules-faithful Monte-Carlo engine.

Reproduces the table in docs/03_CORE_RULES_STATS.md §8 (Playtest Report).
Run:  python tools/playtest_sim.py        (~1-2 min for all matchups)

Modelled faithfully: Clash resolution (AD vs Hit Target, defense pool capped
at incoming hits, Critical Snap +1 dmg & Momentum), flat weight-of-numbers
melee bonus at 4+ models, boarding actions against Structure at crew save 5+,
reactor overheats, Momentum earn/spend with the documented caps and simple
spend policies. Abstracted (documented limitations): LOS blocking reduced to
static forest cover zones; movement is greedy Manhattan stepping on a
30x18-stud board matching printables/warbrick_battlefield_mat.pdf.
"""
import random, statistics

W, H = 30, 18                      # studs; matches the printable mat
FOREST_A = [(2, 2), (6, 4)]        # static cover zones per side
FOREST_B = [(24, 14), (27, 16)]

class Side:
    def __init__(self): self.mom = 0; self.crits = 0; self.spent = 0; self.earned = 0; self.studs = 0

def roll(n): return [random.randint(1, 6) for _ in range(n)]
def eff_pool(u): return u["size"] if u["kind"] == "squad" else u.get("pool", 6)
def alive(u): return u["size"] > 0 if u["kind"] == "squad" else u.get("structure", 1) > 0
def cheb(a, b): return max(abs(a[0]-b[0]), abs(a[1]-b[1]))

def cover_bonus(u, forest):
    return 1 if any(cheb(u["pos"], f) <= 2 for f in forest) else 0

def apply_damage(u, dmg):
    if u["kind"] in ("vehicle", "mech"): u["structure"] -= dmg
    else: u["size"] -= dmg
    return not alive(u)

def melee_bonus(u):               # flat +1 AD while 4+ models remain (docs/03 §6)
    return 1 if u["kind"] == "squad" and u["size"] >= 4 else 0

def resolve_shoot(shooter, target, sides, forest_t):
    w = shooter["weapons"][0]; ad = w["ad"]; ht = w["ht"]; S = sides[shooter["side"]]
    def ra():
        atk = roll(ad); return sum(1 for d in atk if d >= ht), any(d == 6 for d in atk)
    hits, crit = ra()
    if hits == 0 and S.mom > 0:                       # attacker rerolls a blank pool
        S.mom -= 1; S.spent += 1
        h2, c2 = ra()
        if (h2, c2) > (hits, crit): hits, crit = h2, c2
    cb = cover_bonus(target, forest_t)
    def rd():
        defs = roll(min(eff_pool(target), hits))
        return sum(1 for d in defs if d >= target["save_t"] - cb)   # cover improves save
    saves = rd(); net = max(0, hits - saves) + (1 if crit else 0)
    T = sides[target["side"]]
    if T.mom > 0 and net * 2 >= eff_pool(target):     # defender emergency reroll vs lethal threat
        T.mom -= 1; T.spent += 1
        saves = rd(); net = max(0, hits - saves) + (1 if crit else 0)
    if crit: S.mom = min(3, S.mom + 1); S.earned += 1; S.crits += 1
    return apply_damage(target, net)

def resolve_melee(att, dfd, sides):
    """Squad-vs-squad clash OR squad boarding a vehicle/mech (crew save 5+)."""
    if dfd["kind"] in ("vehicle", "mech"):            # boarding: attack the crew inside
        ad = att.get("melee", 3) + melee_bonus(att)
        dice = roll(ad); hits = sum(1 for d in dice if d >= 4); crit = any(d == 6 for d in dice)
        pool = min(eff_pool(dfd), hits); defs = roll(pool)
        saves = sum(1 for d in defs if d >= 5)       # unarmored crew
        net = max(0, hits - saves) + (1 if crit else 0)
        S = sides[att["side"]]
        if crit: S.mom = min(3, S.mom + 1); S.earned += 1; S.crits += 1
        return apply_damage(dfd, net), False
    a_ad = att.get("melee", att["weapons"][0]["ad"]) + melee_bonus(att)
    d_ad = dfd.get("melee", dfd["weapons"][0]["ad"]) + melee_bonus(dfd)
    def res(ad, tgt):
        dice = roll(ad); hits = sum(1 for d in dice if d >= 4); crit = any(d == 6 for d in dice)
        pool = min(eff_pool(tgt), hits); defs = roll(pool)
        saves = sum(1 for d in defs if d >= tgt["save_t"])
        return max(0, hits - saves) + (1 if crit else 0), crit
    n1, c1 = res(a_ad, dfd); n2, c2 = res(d_ad, att)
    for sid, c in ((att["side"], c1), (dfd["side"], c2)):
        if c: S = sides[sid]; S.mom = min(3, S.mom + 1); S.earned += 1; S.crits += 1
    return apply_damage(dfd, n1), apply_damage(att, n2)

def squad(name, size, mov, save_t, rng, ad, ht, melee):
    return dict(kind="squad", name=name, size=size, maxsize=size, mov=mov,
                save_t=save_t, rng=rng, weapons=[dict(ad=ad, ht=ht)], melee=melee)

ARCH = {
 "Line Infantry":  lambda: squad("line",   5, 6, 4, 10, 4, 4, 2),
 "Assault Troops": lambda: squad("asslt",  5, 8, 5,  6, 3, 5, 4),
 "Skirmishers":    lambda: squad("skrmsh", 4, 9, 5, 12, 2, 6, 3),
 "Elite Guard":    lambda: squad("elite",  3, 5, 2,  8, 4, 4, 4)}

def operative(): return dict(kind="operative", name="op", size=1, mov=7, save_t=3, rng=8,
                             weapons=[dict(ad=5, ht=4)], melee=5)
def tank():      return dict(kind="vehicle", name="tank", structure=6, maxst=6, pool=5, mov=8,
                             save_t=3, rng=12, weapons=[dict(ad=4, ht=4)])
def mech():      return dict(kind="mech", name="mech", structure=9, maxst=9, pool=7, mov=7,
                             save_t=2, rng=10, weapons=[dict(ad=4, ht=4)], reactor=True)

STARTS = [[(3, 3), (5, 5), (7, 3), (4, 8), (6, 9)], [(26, 14), (24, 12), (22, 15), (25, 9), (23, 16)]]

OBJECTIVES = ((7, 4), (22, 13), (15, 9))   # center + opposite corners (docs/01 §5)

def play_game(listA, listB, seed, mode="annihilation"):
    """mode='annihilation' reproduces the §8 report table exactly.
       mode='objective' adds end-of-turn Victory Stud scoring per held objective
       (first to 5 wins) and makes idle units seek unheld objectives."""
    random.seed(seed); sides = {0: Side(), 1: Side()}; units = []
    for lst, sid in ((listA, 0), (listB, 1)):
        for i, u in enumerate(lst):
            u["side"] = sid; u["pos"] = STARTS[sid][i % len(STARTS[sid])]; units.append(u)
    turn = 0; winner = None
    while turn < 20:
        turn += 1
        a = any(alive(u) for u in units if u["side"] == 0); b = any(alive(u) for u in units if u["side"] == 1)
        if not (a and b): winner = 0 if a else 1; break
        order = [0, 1] if random.random() < .5 else [1, 0]   # command phase approximated
        for sid in order:
            mine = [u for u in units if u["side"] == sid and alive(u)]
            foes = [u for u in units if u["side"] != sid and alive(u)]
            forest = FOREST_A if sid == 0 else FOREST_B
            def holder(o):
                best = min((u for u in units if alive(u)), key=lambda u: cheb(u["pos"], o), default=None)
                return best["side"] if best and cheb(best["pos"], o) <= 2 else None
            for u in list(mine):
                if not alive(u) or not foes: continue
                tgt = min(foes, key=lambda f: cheb(f["pos"], u["pos"]))
                d = cheb(tgt["pos"], u["pos"])
                overheated = u.get("reactor") and random.randint(1, 6) <= 2
                if not overheated and d <= u["rng"]:
                    resolve_shoot(u, tgt, sides, forest); foes = [f for f in foes if alive(f)]
                else:
                    dest = tgt["pos"]
                    if mode == "objective":   # idle units seek unheld objectives instead of grinding
                        free = [o for o in OBJECTIVES if holder(o) != sid]
                        if free: dest = min(free, key=lambda o: cheb(u["pos"], o))
                    steps = u["mov"]
                    while steps > 0 and d > 1:
                        dx = dest[0] - u["pos"][0]; dy = dest[1] - u["pos"][1]
                        u["pos"] = (u["pos"][0] + (1 if dx > 0 else -1 if dx < 0 else 0),
                                   u["pos"][1] + (1 if dy > 0 else -1 if dy < 0 else 0))
                        steps -= 1; d = cheb(tgt["pos"], u["pos"])
                    if d <= 2: resolve_melee(u, tgt, sides); foes = [f for f in foes if alive(f)]
        for s in sides.values(): s.mom = min(3, s.mom)
        if mode == "objective":
            def holder(o):
                best = min((u for u in units if alive(u)), key=lambda u: cheb(u["pos"], o), default=None)
                return best["side"] if best and cheb(best["pos"], o) <= 2 else None
            for sid in (0, 1):
                sides[sid].studs += sum(1 for o in OBJECTIVES if holder(o) == sid)
            top = max(sides.values(), key=lambda s: s.studs).studs
            if top >= 5 or turn >= 20:
                winner = 0 if sides[0].studs > sides[1].studs else (1 if sides[1].studs > sides[0].studs else None)
                break
    return dict(turn=turn, winner=winner, crits=sum(s.crits for s in sides.values()),
                earned=sum(s.earned for s in sides.values()), spent=sum(s.spent for s in sides.values()),
                studs={0: sides[0].studs, 1: sides[1].studs})

MATCHUPS = [
 ("Line vs Line (mirror)",        lambda: [ARCH["Line Infantry"]()],            lambda: [ARCH["Line Infantry"]()]),
 ("Assault vs Elite",             lambda: [ARCH["Assault Troops"]()],           lambda: [ARCH["Elite Guard"]()]),
 ("Skirmish vs Skirmish",         lambda: [ARCH["Skirmishers"]()],              lambda: [ARCH["Skirmishers"]()]),
 ("Tank+2sq+Op vs 2 squads",      lambda: [tank(), ARCH["Line Infantry"](), operative()], lambda: [ARCH["Assault Troops"](), ARCH["Skirmishers"]()]),
 ("Mech+2sq+Op vs 2 squads",      lambda: [mech(), ARCH["Line Infantry"](), operative()], lambda: [ARCH["Assault Troops"](), ARCH["Skirmishers"]()]),
 ("Swarm(3 skirm) vs tank+elite", lambda: [ARCH["Skirmishers"]() for _ in range(3)],    lambda: [tank(), ARCH["Elite Guard"]()]),
]

if __name__ == "__main__":
    N = 300
    print(f"{'matchup':28} {'A win%':>7} {'B win%':>7} {'cap%':>5} {'avgT':>5} {'crit/gm':>8} {'earn/gm':>8} {'spend/gm':>9}")
    for name, la, lb in MATCHUPS:
        res = [play_game(la(), lb(), 2000 + i) for i in range(N)]
        wA = sum(1 for r in res if r["winner"] == 0); wB = sum(1 for r in res if r["winner"] == 1)
        capn = sum(1 for r in res if r["winner"] is None)
        at = statistics.mean(r["turn"] for r in res); cg = statistics.mean(r["crits"] for r in res)
        en = statistics.mean(r["earned"] for r in res); sp = statistics.mean(r["spent"] for r in res)
        print(f"{name:28} {100*wA/N:7.1f} {100*wB/N:7.1f} {100*capn/N:5.1f} {at:5.1f} {cg:8.1f} {en:8.1f} {sp:9.1f}")
