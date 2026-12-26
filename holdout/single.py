"""Variants for text models with a single objective column or no objective.

Indices refer to the pinned NL row and column order. Many of these objectives
just name a variable. Change the economics or physical inputs that determine
its value. Labels containing "sensitivity" flag changes to model equations
where no feasibility argument is assumed.
"""
import math
import random


def generate(name: str, data: bytes, rng: random.Random) -> tuple[bytes, str]:
    if name.startswith("parabol5_"):
        # The discretized control penalty has half weight at the endpoints.
        # Only split off the objective row, as the dynamics occupy millions of lines.
        head, tail = data.split(b"\nC1\n", 1)
        scale = rng.uniform(.9, 1.1)
        for value in (b"3.95e-6", b"1.975e-6"):
            head = head.replace(b"\nn" + value + b"\n", f"\nn{float(value)*scale:.16g}\n".encode())
        return head + b"\nC1\n" + tail, "control_penalty"

    lines = data.decode("ascii").split("\n")
    method = _edit(name, lines, rng)
    return "\n".join(lines).encode("ascii"), method


def _edit(name, lines, rng):
    b = lines.index("b") + 1
    r = lines.index("r") + 1
    nv, nc = map(int, lines[1].split()[:2])

    def set_value(i, value):
        lines[i] = f"{lines[i].rsplit(' ', 1)[0]} {value:.16g}"

    def adjust(i, factor):
        set_value(i, float(lines[i].split()[-1]) * factor)

    def literal(text, factor):
        # Match exact numeric tokens in nonlinear expressions only.
        for i, token in enumerate(lines):
            if token == "n" + text:
                lines[i] = f"n{float(text)*factor:.16g}"

    if name in ("camcns", "gancns", "korcns"):
        # Fixed tariff, input or tax rate. Keep its explicit start in sync.
        col = {"camcns": 91, "gancns": 6, "korcns": 61}[name]
        start = next(i for i in range(b + nv + 1, r - 1) if lines[i].startswith(f"{col} "))
        scale = rng.uniform(1.005, 1.015)
        for i in (b + col, start):
            adjust(i, scale)
        return "equilibrium_input_sensitivity"
    if name == "st_robot":
        # Generate nearby unit vectors (x,y), (u,v) and (z,sqrt(1-z²)).
        # Row 2 determines the remaining sine, whose magnitude is below .3.
        x, u, z = rng.uniform(.66, .68), rng.uniform(.95, .96), rng.uniform(.39, .42)
        y, v = math.sqrt(1 - x*x), -math.sqrt(1 - u*u)
        set_value(r, .004731*x*u - .1238*x - .3578*y*u - .001637*y - .9338*v + z)
        set_value(r + 1, .2238*x*u + .2638*x + .7623*y*u - .07745*y - .6734*v - z)
        set_value(r + 7, -.7623*x + .2238*y)
        return "robot_target"
    if name == "st_e02":
        # Choose an interior point on the third surface, then fit the other two.
        x, y = rng.uniform(6.2, 6.4), rng.uniform(3.7, 3.9)
        z = 150 + .5*(x + y)**2
        set_value(r, 30*x - 6*x*x - z)
        set_value(r + 1, 20*y - 12*y*y - z)
        return "surface_intersection"
    if name == "st_e06":
        # After y=3x and z=50-4x, z²-k*y³*x crosses zero on [0,12.5].
        literal("1.69e-4", rng.uniform(.93, 1.07))
        return "reaction_coefficient"
    if name.startswith(("rocket", "glider")):
        # Uniformly expand the allowable thrust or lift coefficient.
        cap = "0 0 3.5" if name.startswith("rocket") else "0 0 1.4"
        scale = rng.uniform(1.02, 1.08)
        for i in range(b, b + nv):
            if lines[i] == cap:
                adjust(i, scale)
        return "control_limit"
    if name.startswith("lnts"):
        literal("100", rng.uniform(1.02, 1.08))
        return "acceleration_sensitivity"
    if name == "hvycrash":
        literal("4.37e-3", rng.uniform(.98, 1.02))
        return "landing_dynamics_sensitivity"
    if name == "wallfix":
        adjust(r + 1, rng.uniform(1.01, 1.03))
        return "equilibrium_constant_sensitivity"
    if name == "super3t":
        adjust(r + 238, rng.uniform(.98, .99))
        return "plant_balance_sensitivity"
    if name == "feedtray2":
        # Relax only the active allowance in the twelve 1000 + .024 limits.
        limit = 1000 + .024 * rng.uniform(1.02, 1.08)
        for i in range(r, r + 12):
            set_value(i, limit)
        return "tray_limit"
    if name.startswith("wastepaper"):
        adjust(r + 4 * int(name[-1]) + 4, rng.uniform(1.02, 1.08))
        return "waste_limit"
    if name in ("saa_2", "ex7_2_2", "prob06"):
        row = {"saa_2": 4001, "ex7_2_2": 4, "prob06": 0}[name]
        adjust(r + row, rng.uniform(.93, .98) if name == "saa_2" else rng.uniform(1.02, 1.07))
        return "relaxed_inequality"
    if name.startswith("ex14_"):
        # Preserve the +/- residual pair, including non-adjacent pairs.
        if name in ("ex14_1_7", "ex14_1_8"):
            literal(".485" if name.endswith("_7") else "10", rng.uniform(.96, .99))
        else:
            scale = rng.uniform(.98, .995)
            target = next(abs(float(x[2:])) for x in lines[r:r+nc] if x.startswith("1 ") and float(x[2:]))
            for i in range(r, r + nc):
                if lines[i].startswith("1 ") and abs(float(lines[i][2:])) == target:
                    adjust(i, scale)
        return "residual_target"
    if name.startswith("csched") or name == "prob07":
        for i in range(lines.index("C0") + 1, lines.index("C1")):
            if lines[i].startswith("n"):
                value = float(lines[i][1:])
                if value < 0 or (name == "prob07" and value > 100):
                    lines[i] = f"n{value*rng.uniform(.95, 1.05):.16g}"
        return "scheduling_prices" if name.startswith("csched") else "equipment_cost"
    if name == "prob09":
        literal("100", rng.uniform(.9, .97))
        return "valley_curvature"

    # Each J record lists (column, coefficient) pairs for one constraint.
    rows = {}
    for i, token in enumerate(lines):
        if token.startswith("J"):
            row, count = map(int, token[1:].split())
            rows[row] = {int(lines[k].split()[0]): k for k in range(i + 1, i + count + 1)}
    objective = int(lines[lines.index("G0 1") + 1].split()[0])
    uses = [j for j in rows if objective in rows[j]]
    if name.startswith(("kan_", "ann_")):
        # The final row only denormalizes the output. Perturb the preceding
        # aggregation and enclose its new range using the hidden units' bounds.
        out, = rows[uses[0]].keys() - {objective}
        j, = [j for j in rows if out in rows[j] and j != uses[0]]
        lo = hi = float(lines[r + j].split()[1])
        for col, k in rows[j].items():
            if col == out:
                continue
            adjust(k, rng.uniform(.95, 1.05))
            if name.startswith("kan_"):
                weight = -float(lines[k].split()[1])
                ends = [weight * float(x) for x in lines[b + col].split()[1:]]
                lo += min(ends)
                hi += max(ends)
        if name.startswith("kan_"):
            _, old_lo, old_hi = lines[b + out].split()
            lines[b + out] = f"0 {min(lo, float(old_lo)):.16g} {max(hi, float(old_hi)):.16g}"
        return "network_readout"
    if name.startswith(("eg_", "knp", "ex7_3_")) or name in ("maxmin", "st_e30", "st_e31"):
        paired = name.startswith("ex7_3_") and name != "ex7_3_6"
        for k, j in enumerate(uses):
            if not paired or k % 2 == 0:
                scale = rng.uniform(1.02, 1.08)
            i = rows[j][objective]
            # All bounded epigraph variables here are nonnegative. Weaken
            # both sides of each tolerance pair together.
            positive_limit = name.startswith("st_") or (name == "ex7_3_6" and j == 16)
            adjust(i, 1 / scale if positive_limit else scale)
        return "epigraph_weights"
    if name == "arki0003":
        rate = rng.uniform(.065, .075)
        for t in range(1, 30):
            for offset, sign in ((2100, 1), (2131, -1)):
                set_value(rows[1830][offset + t], sign / (1 + rate)**t)
        return "discount_rate"
    if name.startswith("ex8_3_"):
        # One shared feed concentration across all five inlets. The binary
        # mixture in case 9 also requires complementary fractions.
        scale = rng.uniform(.96, 1.04)
        stride = 5 if name.endswith("_8") else 4
        for j in range(5):
            if name.endswith("_9"):
                set_value(rows[2*j][73 + j], -.45 * scale)
                set_value(rows[2*j + 1][73 + j], .45 * scale - 1)
            else:
                adjust(rows[stride*j][nv - 5 + j], scale)
        return "feed_concentration_sensitivity"
    if name == "gsg_0001":
        # Change the unit charge before discounting, preserving its time profile.
        scale = rng.uniform(.93, .98)
        for col in range(44, 55):
            adjust(rows[0][col], scale)
        return "operating_prices"
    if name.startswith("multiplants") or name == "tanksize":
        # Preserve repeated prices across time slots. In tanksize the two
        # unit coefficients price different contributions to the tank cost.
        scales = {}
        for col, i in rows[uses[0]].items():
            val = float(lines[i].split()[1])
            if val == 0 or col == objective:
                continue
            key = col if name == "tanksize" else val
            if key not in scales:
                scales[key] = rng.uniform(.93, .98)
            adjust(i, scales[key])
        return "operating_prices"
    raise ValueError(f"no single-column recipe for {name}")
