# Qubit High Sensitivity on Agilent Biotek plate reader

This protocol performs the Qubit High Sensitivity assay in 96-well plate format. It uses half the amount of reagents as a standard Qubit assay and the range of quantification is 0-50 ng/uL. The analysis is performed with the aid of a Hamilton Microlab Prep liquid handling robot.

## Input

**DNA samples must be in Eppendorf TwinTec LoBind PCR plates (CAT#: E0030129512)**
- Extracted gDNA in 96-well PCR plates

## Key output
- Plate Qubit readings in `.txt` format
- Normalization hit picking files for the Hamilton ML Prep: `*_intDil.csv`, `*_intSamp.csv`, `*_finalDil.csv`, `*_finalSamp.csv`
- Normalization summary file `*_stats.csv`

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

Don't forget to make additional volume to account for dead space in the 60mL and 1.5mL containers. 

1. Prepare at least 11,000 uL of 199:1 Qubit HS buffer:dye solution (10,945 uL buffer:55 uL dye). Excess can be stored in the black Hamilton 60uL reservoirs, at 4C. Recommendation is to make 50,000 uL (49,750 uL buffer:250 uL dye) at once. Imprecision can be tolerated since new standard curves are generated each time.
2. Aliquot at least 30 uL of Qubit HS standard 0 (0 ng/uL) and 30 uL of Qubit HS standard 1 (10 ng/uL) into two separate 1.5 mL LoBind tubes. This can be stored indefinitely at 4C so filling the tubes is recommended.

## Protocol

### 1a. [ML Prep] Make the standards plate

This workflow performs 1:1 serial dilutions to obtain a sequence of 8 concentrations for building a standard curve. In ng/uL: `10.0, 5.0, 2.5, 1.25, 0.625, 0.3125, 0.15625, 0.0`. Since 5 uL of standards is used to build the standard curve and 1 uL is used for the sample assay, this corresponds to the following sample concentrations, in ng/uL: `50.0, 25.0, 12.5, 6.25, 3.125, 1.5625, 0.78125, 0.0`.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
|---------| ---------
|**1** HHS [`empty`] |**5** [`empty`]
|**2** [`1.5mL carrier`] Qubit HS <br> STD 1 [`1A`], STD 2 [`1B`] |**6** [`tips`] 300 uL conductive
|**3** [`dilution plate`] Axygen PCR |**7** [`tips`] 50 uL conductive
|**4** [`std plate`] Costar flat bottom |**8** [`reagents`] 60 uL troughs <br> 10mM Tris [`1`], Qubit HS [`5`]

Run the program and transfer the [`std plate`] to the plate reader.

### 1b. [Plate reader] Measure the standards

Open the `qubit-HS-96/agilent-biotek/Biotek-protocol_QubitHS-96.prt` protocol on the BioTek software. Press the `▶` button to read the standards plate. The plate reader will shake the plate for 30 seconds before performing the reading.

Once the standards reading is done, you will be prompted to save the experiment. Name the file following the format: `{YYYYMMDD}_{PLATEID}_QubitHS.txt`

Do not exit the program and proceed to the next step.

### 2a. [ML Prep] Make the samples plate

`[PLATE_QUBIT] 01 - Prepare Standards`

This workflow prepares a sample assay plate at a 99 uL Qubit HS: 1 ul sample ratio.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
|---------| ---------
|**1** HHS [`empty`] |**5** [`empty`]
|**2** [`empty`] |**6** [`tips`] 300 uL conductive
|**3** [`sample plate`] samples in LoBind plate |**7** [`tips`] 50 uL conductive
|**4** [`assay plate`] Costar flat bottom |**8** [`reagents`] 60 uL troughs <br> 10mM Tris [`1`], Qubit HS [`5`]

Run the program and transfer the [`std plate`] to the plate reader.

### 2b. [Plate reader] Measure the samples

`[PLATE_QUBIT] 02 - Aliquot Samples`

Press the `▶` button to read the samples plate. The sample concentration will be stored as `conc_adj`. Next, use the export button to save the concentrations to a [experiment naming scheme]`.txt` file.

### 3. Convert the output to a usable .csv

Use the `biotek-to-csv` script to convert the Biotek output to CSV format. The script strips Windows carriage returns and can accept a filename or `stdin` as input.

```bash
# plate naming format: {YYYYMMDD}_{PLATEID}_QubitHS.txt
plate="20260424_2026-HDGP-01-DNA_QubitHS.csv" 
scripts/biotek-to-csv ${plate} > $(echo ${plate} | sed -e 's/\.txt$/.csv/')
```

### Extra
Deck markdown template
| Pos 1-4 | Pos 5-8 |
|---------| ---------
|**1** HHS [`empty`] |**5** 
|**2**        |**6**
|**3**        |**7**
|**4**        |**8**
