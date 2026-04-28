#! /usr/bin/env python
import numpy as np
import scipy

# read in data
infilename = "20260416_TestExperiment01_Plate01_QubitHS.csv"
infile = open(infilename, 'r').readlines()
data = [x.strip().split(',') for x in infile[1:]]
data = [[x[0],float(x[1])] for x in data]

# output files
samp_name = infilename.strip('.csv')
samp_stats_file = '{}_stats.csv'.format(samp_name)
int_samp_file = '{}_intSamp.csv'.format(samp_name)
int_dil_file = '{}_intDil.csv'.format(samp_name)
final_samp_file = '{}_finalSamp.csv'.format(samp_name)
final_dil_file = '{}_finalSamp.csv'.format(samp_name)

# plate positions
dil_plate_pos = 2        # empty plate for dilutions
samp_plate_pos = 3       # plate of samples
illum_plate_pos = 4      # illumina input plate

# illumina prep parameters
illum_max_dna = 10.0  # nanograms, max input into Illumina
illum_min_dna = 6.0 # nanograms, min input into Illumina
illum_final_vol = 6.0   # microliters, vol of Illumina prep start
samp_min_vol = 1.00   # microliters, minimum pipetting volume

# determine which wells need an intermediate dilution step
def int_dil_check(x, vol=6.0, max_dna=10., min_samp_v=1.0):
    samp_vol = min(vol, max_dna/x)
    return(samp_vol < samp_min_vol)

well, conc = zip(*data)
int_dil_wells = [int_dil_check(x, illum_final_vol, illum_max_dna, samp_min_vol) 
                 for x in conc]
data = list(zip(well, conc, int_dil_wells))

# calculate intermediate dilution parameters

# this requires solving a system of inequalities with constraints
# without a single solution
# we will exploit cs*vs = cd*(vs+vd) --> min(|cd*(vs+vd) - cs*vs|)
# subject to the constraint vs + vd > 6
# and other bounds on variables
# to solve for the minimum volume of sample > 1uL to build the intermediate step
def dil_calc(x,min_vol=1.0,max_vol=6.0,max_dna=10.0,max_well=50.0,min_conc=1.6):
    max_conc = max_dna/min_vol
    # objective function
    def objective(x):
        vs, cs, vd, cd = x
        return abs(cd*vs + cd*vd - cs*vs)
    # constraint
    cons = [{'type': 'ineq', 'fun': lambda x: x[0] + x[2] - max_vol}]
    # solve
    initial_guess = [min_vol, x, max_vol, np.mean([1,max_conc])]
    bounds = [(min_vol,max_vol), (x,x), (min_vol,max_well-min_vol), 
              (min_conc,max_conc)]
    popt = scipy.optimize.minimize(objective, initial_guess, constraints=cons, 
                                   bounds=bounds, method="SLSQP").x
    return list(popt)

# solve all intermediate dilutions
int_dil_dict = dict([[y[0], dil_calc(y[1])] for y in [x for x in data if x[2]]])

# now calculate all dilution parameters
final_dil = []
int_dil = []
for x in data:
    well, conc, intermed = x
    warn = "NA"
    final_source_plate = samp_plate_pos
    if conc < (illum_min_dna/illum_final_vol):
        warn = "WARN:[DNA] < {} ng/uL".format(illum_min_dna/illum_final_vol)
    if intermed:
        vs, cs, vd, conc = int_dil_dict[well]
        int_dil.append([well, samp_plate_pos, vs, cs, dil_plate_pos, vd, conc])
        final_source_plate = dil_plate_pos 
    samp_vol = min(illum_final_vol, illum_max_dna/conc)
    dil_vol = illum_final_vol - samp_vol
    final_conc = samp_vol*conc/illum_final_vol
    if dil_vol < samp_min_vol:
        samp_vol = 6.0
        dil_vol = 0.0
        final_conc = conc
    final_dil.append([well, final_source_plate, samp_vol, conc, 
                      illum_plate_pos, dil_vol, 
                      final_conc, intermed,
                      warn])

# Illumina input stats
outfile = open(samp_stats_file, 'w')
_ = outfile.write('Well,FinalConc,IllumVol,Intermed,Warn\n')
for d in final_dil:
    well, _, sampvol, sampconc, _, _, finalconc, intermed, warn = d
    _ = outfile.write('{},{},{},{},{}\n'.format(well, finalconc, 
                                                illum_final_vol, 
                                                intermed, warn))
outfile.close()

# intermediate - diluent
outfile = open(int_dil_file, 'w')
_ = outfile.write('ReagentName,TargetSite,TargetWell,ReagentVolume\n')
for x in int_dil:
    well, _, _, _, target, v, _ = x
    _ = outfile.write('{},{},{},{}\n'.format("Tris", target, well, v))
outfile.close()

# intermediate - sample
outfile = open(int_samp_file, 'w')
_ = outfile.write('SourceSite,SourceWell,TargetSite,TargetWell,Volume\n')
for x in int_dil:
    well, source, v, _, target, _, _ = x
    _ = outfile.write('{},{},{},{},{}\n'.format(source, well, target, well, v))
outfile.close()

# final - diluent
outfile = open(final_dil_file, 'w')
_ = outfile.write('ReagentName,TargetSite,TargetWell,ReagentVolume\n')
for x in final_dil:
    well, _, _, _, target, v, _, _, _ = x
    if v == 0:
        continue
    _ = outfile.write('{},{},{},{}\n'.format("Tris", target, well, v))
outfile.close()

# final - sample
outfile = open(final_samp_file, 'w')
_ = outfile.write('SourceSite,SourceWell,TargetSite,TargetWell,Volume\n')
for x in final_dil:
    well, source, v, _, target, _, _, _, _ = x
    _ = outfile.write('{},{},{},{},{}\n'.format(source, well, target, well, v))
outfile.close()
