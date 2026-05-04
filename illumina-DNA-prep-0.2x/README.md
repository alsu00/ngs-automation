Safe stopping points are marked throughout the protocol. The plate can be stored at -20C/4C overnight at these checkpoints. Plates should be briefly spun down before proceeding with the next step.

This protocol uses a distribution plate [`dist plate`] to aid in the distribution of reagents with the multi-channel head. **The same plate should be used in the** [`dist plate`] **position across the entire protocol**.

At microliter volumes, evaporation is an issue. Make sure that samples are promptly taken into the next steps and that any hand plating is timed carefully so that small volume plates (<10 uL) are not left lying around for a long time.

## Input

**IMPORTANT: DNA samples must be in Eppendorf TwinTec LoBind PCR plates (CAT#: E0030129512)**

- Extracted gDNA in 96-well PCR plates, code: `YYYY-PROJECT-##-DNA`
- Plate Qubit readings in `{PLATE}.csv` format

## Output

- Normalization hit picking files for the Hamilton ML Prep: `_intDil.csv`, `_intSamp.csv`, `_finalDil.csv`, `_finalSamp.csv`
- Normalization summary file `_stats.csv`
- Pooled libraries (12 libraries per pool)
- 96-well plate of unpooled libraries, eluted but beads not removed

## Equipment and consumables

Hamilton Microlab Prep materials

- (multiple) 300 uL tips filter non-sterile conductive (CAT#: 235903)
- (1-2) 50 uL tips filter non-sterile conductive (CAT#: 235948)
- (1) 60 uL reservoir carrier (CAT#: 6600700-01)
- (4) 60 uL reservoir (CAT#: 56604-02)
- (1) 15 mL falcon tube carrier
- (1) 1.5 uL tube carrier (CAT#: 6600409-01)

Other consumables

- (3) Corning Axygen full skirt nonsterile PCR plate (CAT#: PCT-96-FS-C)
- (2) 1.5 mL Eppendorf DNA LoBind microcentrifuge tubes (CAT#: 5414203)

## Protocol

### Step 0. Calculate Illumina input normalization quantities (6uL @ 0.83-1.67 ng/uL)

- Run script `scripts/normalize_input.py {PLATE}_QubitHS.csv` to generate normalization hit picking files for the Hamilton ML Prep: `{PLATE}_intDil.csv`, `{PLATE}_intSamp.csv`, `{PLATE}_finalDil.csv`, `{PLATE}_finalSamp.csv`
- Copy normalization summary file `{PLATE}_stats.csv` to appropriate SQL DB folder

### Step 1. Make Illumina input plate (45 min)

This step prepares input samples for the Illumina prep. We are targeting 6 PCR cycles and 0.2× volumes, so the input should be 5-10ng of gDNA in 6uL (0.83-1.67 ng/uL).

How this protocol is run depends on the output of `Step 0`: if concentrations are low and intermediate dilutions aren’t needed (empty intermediate hit picking files), then the `[ ILLUMINA ] 1 - input plate setup - 0.2x - NOINT` program should be run on the ML Prep. The intermediate dilution plate in Deck position 3 can be omitted. If an intermediate dilution step is needed for at least 1 well, then then the `[ ILLUMINA ] 1 - input plate setup - 0.2x - NOINT` program should be used. Then, an intermediate dilution plate must be in position [`2`].

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`empty`] |
| **2** [`PCR plate`] empty Axygen | **6** [`tips`] 50 uL |
| **3** [`PCR plate`] samples LoBind | **7** [`tips`] 50 uL |
| **4** [`PCR plate`] empty LoBind | **8** [`60 uL rack`] Tris in [`1`] |

## [SAFE STOPPING POINT]

### Step 2. Tagment

By hand:

- Make 500uL Tagmentation Master Mix (TMM) in 1.5 uL Eppendorf:
    - 250 uL BLT
    - 250 uL TB1
- Place tube of TMM into position [`1A`] of the 1.5 uL tube carrier.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`tips`] 300 uL |
| **2** [`empty`] | **6** [`tips`] 50 uL |
| **3** [`dist plate`] new Axygen PCR | **7** [`1.5uL rack`] TMM in [`1A`] |
| **4** [`PCR plate`] Normalized sample input | **8** [`empty`] |

By hand:

- Remove [`dist plate`] from deck
- Pipette 4uL of TMM from [`dist plate`] Column `1` to each well of [`samples`], pipette 10× to mix.
- Seal [`samples`]
- Put [`samples`] in thermocycler, run the `Tagment` program
- Briefly and gently spin down [`samples`]

### Step 3. Tagment stop

By hand:

- Warm TSB in hand and mix by inversion until completely dissolved. TSB will foam if shaken vigorously.
- Add 260uL TSB into 1.5mL Lobind.  **Avoid foam/bubbles during pipetting, and aspirate/dispense carefully**.
- Place tube of TSB into position [`3A`] of the 1.5 uL tube carrier.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`tips`] 300 uL |
| **2** [`empty`] | **6** [`tips`] 50 uL |
| **3** [`dist plate`] Axygen PCR | **7** [`1.5uL rack`] TSB in [`3A`] |
| **4** [`PCR plate`] Tagmented DNA | **8** [`empty`] |

By hand:

- Remove [`sample`] and [`dist plate`] from deck
- Pipette 2uL of TSB from `COL 2` of [`dist plate`] into each well of [`sample`]. Pipette >10× to mix.
- Seal sample plate
- Put samples in thermocycler, run the `Tagment Stop` program
- Briefly and gently spin down [`samples`]

### Step 4. Post-tagmentation cleanup

04. Post-tagment cleanup 

By hand:

- Pull out barcode plate for `Step 5` from the -20 and thaw (keep sealed until ready for use). Record the barcode index set used.
- Add TWB into black 60mL reservoir. TWB is provided in a 50uL conical in the Illumina kit; all of this can be transferred to the 60uL reservoir and stored in at 4C.
- Place reservoir of TWB into position [`1`] of the 60mL reservoir carrier.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`tips`] 300 uL |
| **2** [`tips`] 300 uL | **6** [`tips`] 50 uL |
| **3** [`magnet`] | **7** [`tips`] 50 uL |
| **4** [`samples`] Tagmented DNA | **8** [`60uL rack`] TWB in [`2`] |

By hand:

- Quickly unload the deck and proceed to the next step. [`samples`] should be in 20uL of TWB.

### Step 5. PCR

By hand:

- Make 920 uL PCR Master Mix (PCRMM) in 1.5 uL LoBind tube
    - 460 uL EPM
    - 460 uL nuclease-free water
- Gently and quickly spin down barcode plate to collect liquid.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`tips`] 300 uL |
| **2** [`magnet`] | **6** [`tips`] 50 uL |
| **3** [`dist plate`] Axygen PCR | **7** [`PCR plate`] barcode primers |
| **4** [`samples`] Samples in TWB | **8** [`1.5uL rack`] PCRMM in [`5A`] |

By hand:

- Remove [`dist plate`] [`samples`] from deck
- Add 2 uL of `barcode primers` to corresponding wells of [`samples`]. Make sure the index set used has been noted down.
- Add 8 uL of PCRMM from [`dist plate`] `COL 3` to all wells of [`samples`]. Mix 10× with pipette.
- Seal plate
- Put samples in thermocycler, run `PCR 6 cycles` program
- Briefly and gently spin down to collect liquid. Do not unseal until the very beginning of `Step 6b`.

## [SAFE STOPPING POINT]

### Step 6a. Prepare plates for post-PCR size selection

While the robot will handle the distribution of reagents to columns and the larger plate, pipetting of the 3uL bead plate must be done by hand for consistency with small volumes. Because of evaporation concerns, **do not begin this step until** `Step 5` **is complete**.

By hand:

- Vortex Sample Purification Beads (SPB/IPB; 15 mL conical provided with the Illumina kit) until well-mixed.
- Load SPB tube into 15 mL tube carrier in position [`1A`]
- Load 15 mL conical with nuclease-free water into 15 mL tube carrier in position [`4A`]

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`empty`] |
| **2** [`tips`] 50 uL | **6** [`tips`] 300 uL |
| **3** [`dist plate`] Axygen PCR | **7** [`PCR plate`] EP1 Axygen (empty)  |
| **4** [`empty`] | **8** [`15mL rack`] SPB/IPB in [`1A`], water in [`1D`] |

By hand:

- Don’t remove plate EP1, as it’s needed for `Step 6b`.
- Save [`dist plate`] for the manual pipetting steps at the beginning of `Step 6`. Column 6 has SPB/IPB and Column 7 has water.

### Step 6b. Post-PCR size selection

By hand:

- Unseal the PCR product plate from `Step 5`.
- It is important to be consistent with volumes because of the way that size selection works. To help maintain consistency, add 2uL of nuclease-free water from Column 7 of from `Step 6`’s [`dist plate`] to each well of the PCR product plate.
- Pipette 3uL of SPB/IPB from Column 6 of the same [`dist plate`] to every well of a fresh Axygen 96-well PCR plate to make `Plate EP2`.
- Proceed quickly to set up and run the protocol.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`empty`] |
| **2** [`magnet`] | **6** [`tips`] 50 uL |
| **3** [`tips`] 50 uL | **7** [`PCR plate`] EP1 Axygen |
| **4** [`PCR plate`] post-PCR samples | **8** [`PCR plate`] EP2 LoBind |

Proceed quickly to the next step.

### Step 7: etoh washes & elute

By hand:

- Mix 80% etoh in a 50mL conical (~40mL 96% ethanol + ~20mL nuclease-free water). Pour half into a 60mL reservoir and put in the 60mL rack at position [`3`]. This can be stored at 4C for a few days but should be made fresh if the interval between preps is longer.
- Pour Resuspension Buffer (RSB) from the Illumina kit into a 60mL reservoir and place it in the 60mL rack at position [`5`]. This can be stored indefinitely at -20C/4C.

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`tips`] 300 uL |
| **2** [`magnet`] | **6** [`tips`] 50 uL |
| **3** [`tips`] 50 uL | **7** [`tips`] 50 uL |
| **4** [`60mL rack`] 80% etoh in [`3`], RSB in [`5`]  | **8** [`PCR plate`] EP2 LoBind |

Unfortunately, it’s difficult to effectively elute library off beads and to remove the eluate without aspirating some of the beads. We will perform quantification and pooling without isolating library off beads, then remove beads from the pooled libraries later.

## [SAFE STOPPING POINT]

### Step 8: library pooling

By hand:

- Prepare a Hamilton Small Tube rack with 8 LoBind tubes from A1-A6 and B1-B2.
- Run script `python scripts/library_pooling.py {PLATE}-ILLUM_QubitHS.csv` to generate hit picking files for the Hamilton ML Prep: `{PLATE}-ILLUM_LibraryPools.csv`

Deck configuration:

| Pos 1-4 | Pos 5-8 |
| --- | --- |
| **1** [`HHS`] | **5** [`empty`] |
| **2** [`empty`] | **6** [`empty`] |
| **3** [`tips`] | **7** [`tips`] 50 uL |
| **4** [`1.5mL rack`] with `8` empty LoBinds  | **8** [`PCR plate`] EP2 LoBind w/samples |

