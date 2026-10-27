"""Generate three finite assignment targets with a new count restriction."""
from pathlib import Path
import discopt.modeling as dm

root = Path(__file__).resolve().parent
for name, signed, kind in [('bounded', False, 'bounds'),
                           ('budget', False, 'coupled'), ('signed', True, 'coupled')]:
    n, groups = 9, 3
    model = dm.Model('constrained-' + name)
    x = model.binary('x', shape=(n, groups))
    for i in range(n):
        model.subject_to(sum(x[i, g] for g in range(groups)) == 1)
    if kind == 'bounds':
        model.subject_to(sum(x[i, 0] for i in range(n)) >= 2)
        model.subject_to(sum(x[i, 0] for i in range(n)) <= 4)
    else:
        model.subject_to(sum(2*x[i, 0]+x[i, 1] for i in range(n)) <= 5)
    objective = -11
    for g in range(groups):
        for i in range(n):
            objective += (11*g-g*i)*x[i, g]
            for j in range(i+1, n):
                coefficient = j-i-15-g if signed else (g+1)*(j-i)**2+1
                objective += coefficient*x[i, g]*x[j, g]
    model.minimize(objective)
    model.to_nl(str(root / (name + '.nl')))
