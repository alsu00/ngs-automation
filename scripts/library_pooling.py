#! /usr/bin/env python

"""
incomplete library pooling script
algorithm is set up, just needs to be implemented
"""

import scipy
import numpy as np

wells = [1.5, 1.5, 2., 3, 1., 4, 2, 1.5, 1.5, 2, 3, 1.]
gSizes = [200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200, 200]

np.divide(wells, np.sum(wells))
np.multiply(weights)

def row_pool_calc(c, g, min_vol=1.0, max_vol=11.0):
    weights = np.divide(gSizes, np.sum(gSizes))
    # objective function
    def objective(x, c, w):
        eqs = np.multiply(x, np.multiply(c,w))
        return sum(abs(eqs[:-1] - eqs[1:]))
    # solve
    initial_guess = [2.]*len(x)
    bounds = [[min_vol, max_vol] for x in range(0, len(x))]
    popt = scipy.optimize.minimize(objective, initial_guess, args=(c, weights),
                                   bounds=bounds, method="SLSQP").x
    return list(popt)

row_pool_calc(wells, gSizes)
np.multiply(row_pool_calc(wells, gSizes), wells)
