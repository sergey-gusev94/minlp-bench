import itertools
import json
import random
from fractions import Fraction

from discopt import Model
from discopt._integer_aggregate_row import derive_rows

rng = random.Random(2026102714)
points = negative = repeated = empty = 0
for trial in range(400):
    model = Model('independent-exact-row')
    if trial % 2:
        array = model.integer('x', shape=(1,3), lb=-7, ub=7)
        expressions = [array[0,i-3] for i in range(3)]
        coordinates = [(array,i) for i in range(3)]
    else:
        declared = list(range(3))
        rng.shuffle(declared)
        variables = {i: model.integer(f'x{i}', lb=-7, ub=7) for i in declared}
        expressions = [variables[i] for i in range(3)]
        coordinates = [(variables[i],0) for i in range(3)]
    numerators = [rng.randrange(-8,9) for _ in range(3)]
    if not any(numerators):
        numerators[0] = 1
    exponents = [rng.randrange(4) for _ in range(3)]
    integer_weights = [w*(2**(3-e)) for w,e in zip(numerators,exponents)]
    weights = [Fraction(w,2**e) for w,e in zip(numerators,exponents)]
    a,b,c = rng.randrange(1,8),rng.randrange(-14,15),rng.randrange(-20,21)
    aggregate = sum(float(w)*expr for w,expr in zip(weights,expressions))
    polynomial = (a/8)*aggregate**2+(b/4)*aggregate+c/8
    if trial % 3 == 0:
        model.subject_to(-polynomial >= 0)
    elif trial % 3 == 1:
        model.subject_to(polynomial == 0)
    else:
        model.subject_to(polynomial <= 0)
    original_sense = model._constraints[0].sense
    cuts,stats = derive_rows(model)
    assert len(cuts) == 1,(trial,stats)
    cut = cuts[0]
    discriminant = (16*b)**2-4*a*64*c
    negative += discriminant < 0
    repeated += discriminant == 0
    empty += cut.lower > cut.upper
    for point in itertools.product(range(-7,8),repeat=3):
        points += 1
        aggregate_integer = sum(w*x for w,x in zip(integer_weights,point))
        expected = a*aggregate_integer**2+16*b*aggregate_integer+64*c <= 0
        values = {(id(var),flat):x for (var,flat),x in zip(coordinates,point)}
        affine = sum(w*values[id(var),flat] for (var,flat),w in zip(cut.coordinates,cut.weights))
        actual = cut.lower <= affine <= cut.upper
        assert actual == expected,(trial,point,cut)
    assert model._constraints[0].sense == original_sense
print(json.dumps(dict(models=400,original_points=points,negative_discriminants=negative,repeated_discriminants=repeated,empty_intervals=empty),sort_keys=True))
