#! /usr/bin/env python

"""
incomplete library pooling script

filename handling and positions hardcoded
fragile script
"""

import scipy
import numpy as np
import sys
from itertools import groupby, product

infilename=sys.argv[1]
infile = open(infilename).readlines()

outfilename=infilename.strip('QubitHS.csv') + 'LibraryPools.csv'

# assume 96-well plate
# sort so that letter (row) comes first
def split_text(s):
    groups = list(groupby(s, str.isalpha))
    groups.sort(key=lambda x: not x[0])
    for k, g in groupby(s, str.isalpha):
        yield ''.join(g)

lines = [x.strip().split(',') for x in infile]
lines = [list(split_text(x[0])) + [float(x[1])] for x in lines[1:]]
lines.sort(key=lambda x: x[0])

# pooling function
def pool_calc(c, g, min_vol=1.0, max_vol=11.0):
    """
    c: vector of concentrations in ng/uL
    g: vector of genome size (can be proportion or length in Mbp)
    min_vol: minimum volume per sample to use for pooling
    max_vol: maximum volume per sample to use for pooling
    
    returns a list of uL (per sample)
    """
    assert len(c) == len(g), ("Length of concentration vector != "
                              "genome size weighting vector!")
    weights = np.divide(g, np.sum(g))
    # objective function
    def objective(x, c, w):
        eqs = np.multiply(x, np.multiply(c,w))
        return sum(abs(eqs[:-1] - eqs[1:]))
    # solve
    initial_guess = [2.]*len(c)
    bounds = [[min_vol, max_vol] for x in range(0, len(c))]
    popt = scipy.optimize.minimize(objective, initial_guess, args=(c, weights),
                                   bounds=bounds, method="SLSQP").x
    return list(popt)

# do row-wise pooling
output = []
rows, cols, conc = zip(*lines)
for row in sorted(list(set(rows))):
    row_lines = [x for x in lines if x[0] == row]
    gSizes = len(row_lines) * [1] # temp placeholder
    r, c, cs = zip(*row_lines)
    vols = pool_calc(cs, gSizes, min_vol=2.0, max_vol=8.0)
    vols = ['{:.2f}'.format(x) for x in vols]
    cs = [str(x) for x in cs]
    output.append(list(zip(r,c,cs,vols)))

# make output CSV
sourceSite = 4
targetSite = 5
targetTubes = enumerate(product(['A','B','C','D'],
                                ['1','2','3','4','5','6']))
targetTubes = [[x[0],''.join(x[1])] for x in targetTubes]
targetTubes = dict(targetTubes)

outfile = open(outfilename, 'w')
_ = outfile.write('SourceSite,SourceWell,TargetSite,TargetWell,Volume\n')
for i, pool in enumerate(output):
    for r, c, _, v in pool:
        outline = '{},{},{},{},{}'.format(sourceSite, r+c, targetSite, 
                                          targetTubes[i], v)
        _ = outfile.write(outline + '\n')

outfile.close()
