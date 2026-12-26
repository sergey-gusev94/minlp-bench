"""Variants for product and ratio objectives in the pinned text NL files.

Change the factors, the inputs that determine them or the resource limits.
All row and column indices use MINLPLib's zero-based NL order.
"""
import random


def generate(name: str, data: bytes, rng: random.Random) -> tuple[bytes, str]:
    lines = data.decode("ascii").split("\n")

    def scale(i, factor):
        prefix, value = lines[i].rsplit(" ", 1)
        lines[i] = f"{prefix} {float(value) * factor:.16g}"

    if name.startswith("ann_fermentation_"):
        # Both formulations have the same two hidden units. Change their
        # weights at the unbounded output, keeping the input domain intact.
        row = lines.index("J2 3")
        for i in (row + 1, row + 2):
            scale(i, rng.uniform(.95, 1.05))
        method = "network_readout"
    elif name in ("ex1224", "st_e29"):
        # Each negative coefficient is log(component failure probability).
        # Moving it toward zero lowers system reliability for any selection,
        # so the original reliability upper bounds remain valid.
        for i in range(lines.index("J0 4"), lines.index("J3 3")):
            if " -" in lines[i]:
                scale(i, rng.uniform(.9, .98))
        method = "component_reliability"
    elif name == "ex8_3_7":
        # All five reactor feeds share the first species' concentration.
        # Zero reactor volumes with no recycle still pass the feed through.
        concentration = rng.uniform(5.7, 5.9)
        for col in range(121, 126):
            lines[lines.index(f"{col} -6")] = f"{col} {-concentration:.16g}"
        method = "feed_concentration_sensitivity"
    elif name == "hhfair":
        # Utility in the three periods carries weights 1, beta and beta^2.
        beta = rng.uniform(.9, .935)
        lines[lines.index("n.944")] = f"n{beta:.16g}"
        lines[lines.index("n.891136")] = f"n{beta**2:.16g}"
        method = "discount_factor"
    elif name in ("primary", "st_e32"):
        # Relax the same vapor pressure cap at both temperatures.
        cap = rng.uniform(14.3, 15.4)
        for i in range(lines.index("b") + 1, lines.index("r")):
            if lines[i] == "0 1.4 14":
                lines[i] = f"0 1.4 {cap:.16g}"
        method = "vapor_pressure_limit"
    elif name in ("st_e09", "nvs21") or name.startswith("st_glmp_"):
        # Move nonzero inequality limits outward, leaving the equations
        # defining the factors of a product unchanged.
        for i in range(lines.index("r") + 1, lines.index("C0")):
            kind, value = lines[i].split()
            if kind in ("1", "2") and float(value):
                direction = 1 if kind == "1" else -1
                limit = float(value) + direction * abs(float(value)) * rng.uniform(.03, .1)
                lines[i] = f"{kind} {limit:.16g}"
        method = "relaxed_inequality"
    else:
        raise ValueError(f"unsupported instance {name}")

    return "\n".join(lines).encode("ascii"), method
