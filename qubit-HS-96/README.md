# Qubit High Sensitivity on Agilent Biotek plate reader

This protocol performs the Qubit High Sensitivity assay in 96-well plate format. It uses half the amount of reagents as a standard Qubit assay and the range of quantification is 0-50 ng/uL. The analysis is performed with the aid of a Hamilton Microlab Prep liquid handling robot.

**DNA samples must be in Eppendorf TwinTec LoBind PCR plates (CAT#: E0030129512)**

## Equipment and consumables

Plate reader setup
- (1) Agilent BioTek Synergy LX (CAT#: SLXFA-SN)
- (1) Green FP filter cube EX 485/20, EM 528/20 (CAT#: 8040561)

Hamilton Microlab Prep materials
- (multiple) 300 uL tips
- (multiple) 50 uL tips
- (1) 60 uL reservoir carrier (CAT#: 6600700-01)
- (2) 60 uL reservoir (CAT#: 56604-02)
- (1) 1.5 uL tube carrier (CAT#: 6600409-01)

Other consumables
- (1) Corning Axygen full skirt nonsterile PCR plate (CAT#: PCT-96-FS-C)
- (2) Corning Costar 96-well flat bottom polystyrene plate (CAT#: 3915)
- (1) Qubit dsDNA HS, 500 assay kit (CAT#: Q32854)
- (2) 1.5 mL Eppendorf DNA LoBind microcentrifuge tubes (CAT#: 5414203)

## Setup

1. Prepare at least 11,000 uL of 199:1 Qubit HS buffer:dye solution (10,945 uL buffer:55 uL dye). Excess can be stored in the black Hamilton 60uL reservoirs, at 4C. Recommendation is to make 50,000 uL (49750 uL buffer:250 uL dye) at once. Imprecision can be tolerated since new standard curves are generated each time.
2. Aliquot at least 30 uL of Qubit HS standard 0 (0 ng/uL) and 30 uL of Qubit HS standard 1 (10 ng/uL) into two separate 1.5 mL LoBind tubes. This can be stored indefinitely at 4C so filling the tubes is recommended.

## Protocol

### 1a. [ML Prep] Make the standards plate

Deck configuration:

| Pos 1-4 | Pos 5-8 |
|---------| ---------
|1 HHS [empty] |5 [empty]
|2 [1.5mL carrier] Qubit HS <br> STD 1 [1A], STD 2 [1B] |6 [tips] 300 uL conductive
|3 [dilution plate] Axygen PCR |7 [tips] 50 uL conductive
|4 [assay plate] Costar flat bottom |8 [reagents] 60 uL troughs <br> 10mM Tris [1], Qubit HS [5]

### 1b. [Plate reader] Measure the standards

### 2a. [ML Prep] Make the samples plate

Deck configuration:

| Pos 1-4 | Pos 5-8 |
|---------| ---------
|1        |5 
|2        |6
|3        |7
|4        |8

### 2b. [Plate reader] Measure the samples