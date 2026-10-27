"""Constructed qualification models with independently known exact optima."""
import numpy as np
from discopt import Model


def make_case(name):
    n, count, core, carrier, maximize = {
        'core20': (20, 10, 2, False, False),
        'core32': (32, 16, 3, True, False),
        'core50': (50, 25, 4, False, True),
    }[name]
    model = Model(name)
    x = model.binary('x', shape=(n,))
    model.subject_to(x.sum() == count)
    potential = np.array([i % 7 - 3 for i in range(n)], dtype=float)
    score = np.array([-2 if i < count else 3 for i in range(n)], dtype=float)
    linear = score - (count - 1) * potential
    matrix = np.zeros((n, n))
    for i in range(n):
        for j in range(i+1, n):
            matrix[i, j] = potential[i] + potential[j]
    negatives = 0
    for i in range(core):
        for j in range(core + 3, count):
            matrix[i, j] -= 1
            negatives += 1
        for j in range(count + 1, min(n, count + 4)):
            matrix[i, j] += 1
    objective = 7 + linear @ x + x @ matrix @ x
    expected = 7 - 2*count - negatives
    if maximize:
        objective = -objective
        expected = -expected
    if carrier:
        z = model.continuous('z')
        model.subject_to(objective-z <= 0)
        model.minimize(z)
    else:
        (model.maximize if maximize else model.minimize)(objective)
    return model, expected
