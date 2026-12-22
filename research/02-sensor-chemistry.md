# 02. Sensor chemistry: imprinted polymers, monomer screening and QCM limits

Accessed 2026-12-22 for every source, unless noted.

## Five-line summary

1. **A menthone-imprinted polymer already exists.** Zhang and colleagues published one in 2014, and they chose its monomer by computer from four candidates. Our screen can be new in scope and purpose, but not in kind.
2. **Menthone vapor sensors also exist** (surface-acoustic-wave work from about 1990, a protein-based sensor in 2024), plus one 2025 menthone sensor aimed at seizures that works in liquid. I found no menthone-imprinted *sensor*.
3. **The 200 ppb menthol figure (Percival 2001) was measured in liquid, not air.** The closest terpene sensors in air work at tens of ppm. That is roughly 1,000 times above the "10s of ppb" seen in breath after swallowing peppermint oil.
4. **Computed binding barely separates menthone from menthol.** In a small test screen run here, 7 of 10 monomers bound the two within 1 kcal/mol, which is about the error of the method. Acrylamide clearly preferred menthol. None convincingly preferred menthone.
5. **Humidity is the biggest practical threat.** In one methacrylic-acid sensor, going from 50% humidity to dry air moved the signal by almost 1,400 Hz. A plausible menthone signal is a few Hz.

## How to read the source labels

| Label | Meaning |
|---|---|
| **[Full]** | I opened the full text |
| **[Abstract]** | I opened the abstract (PubMed, OpenAlex or publisher record) |
| **[Page]** | I opened a manual, documentation, patent or database page |
| **[Index]** | Seen only in search-engine excerpts. Treat as **UNVERIFIED** |
| **[Mine]** | My own calculation or inference |
| **[Measured here]** | A calculation I ran for this report on a shared 4-core cloud machine |

## 1. Prior art: has anyone made a menthone MIP or a menthone sensor?

**Yes to both, but I found no sensor that uses a menthone-imprinted polymer.**

### Menthone and menthone-family imprinted polymers

| Work | Template | What they did | Sensor? |
|---|---|---|---|
| **Zhang 2014**, *Modern Food Science and Technology* (Chinese) [Abstract] | **L-menthone** | Simulated 4 monomers (4-vinylbenzoic acid, methacrylic acid, acrylamide, acrylic acid) with PM3 and Amber in HyperChem. Methacrylic acid bound best and was used for synthesis. Imprinted polymer adsorbed more than the blank; maximum 47.84 µmol/g | No. Liquid adsorption |
| Ren 2013, same journal [Abstract] | Menthyl acetate, another proposed seizure compound | Acrylamide in DMF worked best. 5.09 mg/g; separation factor 1.46 for menthyl acetate over menthol | No |
| Hedin-Dahlström 2004, [10.1016/j.tetasy.2004.06.002](https://doi.org/10.1016/j.tetasy.2004.06.002) [Index] | Menthol | Imprinted polymer used to *react* with menthone, steering which menthol isomer forms | No |
| Mugeri 2026, [10.1016/j.rechem.2026.103253](https://doi.org/10.1016/j.rechem.2026.103253) [Abstract] | 1-Phenylmenthol, made from menthone | 191 mg/g on imprinted vs 68 mg/g on blank | No |

**The gap Zhang left is useful.** The abstract says only the predicted winner was synthesized. So the prediction was never tested against a predicted loser. It also does not mention testing against menthol.

### Menthone sensors

| Work | Phase | Type | Menthone result |
|---|---|---|---|
| Chang, Tamiya and Karube 1991, [10.1016/0956-5663(91)85002-E](https://doi.org/10.1016/0956-5663(91)85002-E) [Index] | **Gas** | Lipid-coated 310 MHz surface acoustic wave device | Threshold about **2 ppm** |
| Chang 1991, [10.1016/S0003-2670(00)83003-2](https://doi.org/10.1016/S0003-2670(00)83003-2) [Index] | Gas | Piezoelectric crystal array with a neural network | Indexed under menthone; details not seen |
| Gruber 2011, [10.1039/c0ce00696c](https://doi.org/10.1039/c0ce00696c) [Abstract] | Gas | Calixarene films on a quartz microbalance, tested on "different terpenes" | Crystals hold menthone 1:1, but small solvents such as acetone bound "considerably better" than bulky terpenes |
| Hori 2020, [10.1149/2162-8777/abc1f4](https://doi.org/10.1149/2162-8777/abc1f4) [Abstract] | Gas | Quartz microbalance with a silicon oxide surface | L-Menthone adsorption measured directly; not a selective sensor |
| Teixeira 2024, [10.1016/j.snb.2024.135726](https://doi.org/10.1016/j.snb.2024.135726) [Abstract] | **Gas** | Rat odorant-binding protein on graphene electrodes | Menthone was one of four selectively detected vapors |
| Hu 2025, [10.1002/adhm.202500764](https://doi.org/10.1002/adhm.202500764) [Abstract] | **Liquid** (buffer) | Cu₂O on carbon nanotubes, electrochemical | **0.3 mM** (about 46 mg/L [Mine]); aimed at seizure prediction |
| Know Biological / Sandia patents: [US 11,020,042](https://patents.google.com/patent/US11020042B2/en), [US 11,559,246](https://patents.google.com/patent/US11559246B2/en), [US 11,642,074](https://patents.google.com/patent/US11642074B2/en), [US 11,744,509](https://patents.google.com/patent/US11744509B2/en) [Page] | Gas | Skin collector, miniature gas chromatograph, detector | Name menthone. The text of each also lists **quartz crystal microbalances** as a possible detector. None contains the word "imprinted". A fifth patent in the family, US 11,272,875, also names menthone (report 05) but was not text-searched for "imprinted" |

Two related results: an Arduino electronic nose on mint oil (68% menthone), [10.1556/066.2024.00117](https://doi.org/10.1556/066.2024.00117) [Abstract], and a 12-coating QCM nose that told six mint species apart with up to 90.6% prediction accuracy, [10.3390/chemosensors9020031](https://doi.org/10.3390/chemosensors9020031) [Abstract].

### What I searched (all on 2026-12-22)

| Database | Query | Hits |
|---|---|---|
| PubMed | menthone AND (molecularly imprinted OR imprinted polymer) | 0 |
| PubMed | menthone AND sensor | 2 (Hu 2025 is the relevant one) |
| PubMed | menthone AND ("quartz crystal microbalance" OR QCM) | 0 |
| PubMed | menthone AND ("electronic nose" OR chemiresistor OR "gas sensor") | 1 |
| PubMed | menthol AND (molecularly imprinted OR imprinted) | 6 (Percival 2001 and Xu 2026 relevant) |
| Europe PMC, full text | menthone AND "molecularly imprinted" | 8, none a menthone MIP |
| Europe PMC, full text | "menthone sensor", "sensor for menthone", "menthone-imprinted", "menthone imprinted", "detection of menthone" | 4 (Hu 2025 relevant) |
| Europe PMC, full text | menthone AND ("quartz crystal microbalance" OR QCM) | 8, none a menthone sensor |
| OpenAlex, title and abstract | menthone AND imprinted | 5 (Zhang 2014, Hedin-Dahlström 2004, Mugeri 2026 relevant) |
| OpenAlex, title and abstract | menthone AND sensor | 12 |
| OpenAlex, title and abstract | menthone AND (vapor OR vapour) AND (piezoelectric OR QCM OR QMB OR resonator) | 4 |
| OpenAlex, title and abstract | "menthyl acetate" AND imprinted | 1 (Ren 2013) |
| OpenAlex, full search | "menthone sensor"; "menthone-imprinted" | 0; 0 |
| Crossref | menthone sensor | 509,250 loose matches; top 6 irrelevant |
| Web search | 6 queries on menthone MIP, vapor, seizure and patents, one in Chinese | Found Zhang 2014, Ren 2013, Chang 1991 |

I also text-searched the Google Patents pages above. I did not search Google Patents, Google Scholar, Scopus, Web of Science or CNKI directly, so a missed patent or thesis is possible.

**Safe novelty wording:** "We found no published gas-phase sensor based on a menthone-imprinted polymer, and no menthone MIP study that tests predicted winners against predicted losers with menthol as the competitor."

## 2. Prior MIP sensors for terpenes and ketones

### Table of prior MIP sensors

| Study | Target | Transducer | Monomer / crosslinker / porogen | Phase | Detection limit or range | Selectivity |
|---|---|---|---|---|---|---|
| **Percival 2001**, [10.1021/ac0155198](https://doi.org/10.1021/ac0155198) [Abstract] | L-menthol | QCM | Methacrylic acid / EGDMA / chloroform, 1:4:20:50 with template first [recipe from Cowen 2022, Full] | **Liquid** | **200 ppb**; range 0–1.0 ppm | Favored menthol over similar terpenes; told D- from L-menthol |
| **Iqbal 2010**, [10.3390/s100706361](https://doi.org/10.3390/s100706361) [Full] | α-Pinene, β-pinene, limonene, eucalyptol, terpinene, estragole | 10 MHz QCM, 6 channels | Styrene / divinylbenzene / diphenylmethane | **Air** | About **20 ppm**; linear <20–250 ppm | Tested at 50 ppm. Authors report each film preferred its template |
| Kikuchi 2006, [10.1016/j.stam.2005.12.004](https://doi.org/10.1016/j.stam.2005.12.004) [Abstract] | Terpenes | QCM | Methacrylic acid / not in abstract | **Air** | Not in abstract | "Distinguish[ed] the resemble gas"; only partly reversible, needed a solvent wash |
| Ghatak 2019, [10.1109/ISOEN.2019.8823318](https://doi.org/10.1109/ISOEN.2019.8823318) [Abstract] | Limonene | QCM | Methacrylic acid / EGDMA | Gas | 0.16 Hz/ppm over 1–1,000 ppm | "Selectivity factor" 58% |
| Völkle 2022, [10.1016/j.snb.2021.131293](https://doi.org/10.1016/j.snb.2021.131293) [Index] | Limonene | QCM and chemiresistor | Polystyrene MIP blended with P3HT | Gas | About 50 ppm | Not seen |
| Macagnano 2024, [10.3390/nano14131123](https://doi.org/10.3390/nano14131123) [Full] | Limonene | Chemiresistor nanofibers | Polyacrylic acid in PVP with carbon nanotubes | Gas | **137 ppb** | 72% index vs toluene, α-pinene, linalool, ethanol. Worked best near 50% humidity |
| Jung 2012, [10.5369/JSST.2012.21.5.345](https://doi.org/10.5369/JSST.2012.21.5.345) [Abstract] | Limonene, geraniol | Chemiresistor | Methacrylic acid / EGDMA | Gas | Tested at 500 ppm | Not in abstract |
| Ji 1999, [10.1016/S0003-2670(99)00258-5](https://doi.org/10.1016/S0003-2670(99)00258-5) [Index] | 2-Methylisoborneol, a camphor relative | QCM | Not seen | Unclear | About 200 µg/L [one review, Full] | Imprinted response only 1.1–1.3 times the blank |
| **Hussain 2016**, [10.3390/s16071011](https://doi.org/10.3390/s16071011) [Full] | Formaldehyde, a carbonyl like menthone | 10 MHz QCM | Styrene + methacrylic acid / EGDMA; later allylamine nanoparticles | **Air** | 0.5–1 ppm | About 4 times the blank. **Film failed at 50% humidity** |

Three things to notice:

- **I found no gas-phase MIP sensor for menthol, menthone, camphor or carvone.** Reports for ketones in gas exist mainly for small ones such as acetone. In one, the "acetone" polymer responded more to acetonitrile, its reaction solvent (Cowen 2022 [Full]).
- **The best air results for terpenes used styrene, which cannot form normal hydrogen bonds.** Their selectivity comes from shape and general stickiness, which a monomer binding-energy ranking does not capture [Mine].
- **Solvent leaves its own imprint.** Cowen and Cheffena argue that in gas sensing the porogen (the solvent that makes pores) can act as the template. The polymer can then recognize the solvent instead of the target.

### Verdict on the two draft citations

| Citation | DOI correct? | Claim check |
|---|---|---|
| Percival CJ, Stanley S, Galle M, Braithwaite A, Newton MI, McHale G, Hayes W. *Anal Chem* 2001; 73(17):4225–4228 | Yes, 10.1021/ac0155198 | 200 ppb is right **but in the liquid phase**. The abstract only "envisage[s]" use in the atmosphere |
| Iqbal N, Mustafa G, Rehman A, Biedermann A, Najafi B, Lieberzeit PA, Dickert FL. *Sensors* 2010; 10(7):6361–6376 | Yes, 10.3390/s100706361 | "ppm-level in air" is right. More exactly, tens of ppm. **Menthone and menthol were not tested** |

Cautions about Iqbal 2010:

- Calibration used compressed dry air at 0.5–2% relative humidity, not room air.
- Humidity still caused shifts of up to 40–60 Hz during herb monitoring.
- Cowen and Cheffena read its selectivity figure differently from the authors. They say the terpinene film showed "no selectivity for its target".

## 3. Computational MIP design

### Standard workflow

1. Draw the template and a list of candidate monomers. Find low-energy shapes of each.
2. Build 1:1 template–monomer pairs from many starting positions. Optimize them and keep the lowest-energy structure.
3. Compute ΔE = E(pair) − E(template) − E(monomer).
4. Repeat with solvent and with more monomers per template (1:2 to 1:8).
5. Better studies add molecular dynamics of the full mixture: template, monomer, crosslinker, solvent.
6. Make the top polymer *and* a non-imprinted blank, then measure binding.

Reviews: [Nicholls 2021](https://doi.org/10.3390/polym13172841) [Full], [Rajpal 2023](https://doi.org/10.3390/ijms24076785) [Full], [Suryana 2021](https://doi.org/10.3390/molecules26071891) [Full], [Liu 2021](https://doi.org/10.3390/polym13162657) [Full], [Cowen 2016](https://doi.org/10.1016/j.aca.2016.07.027) [Abstract].

### Monomers usually screened

Acrylic acid, methacrylic acid, acrylamide, methacrylamide, methyl methacrylate and trifluoromethyl acrylic acid are the common library (Rajpal 2023). Studies often add 4-vinylbenzoic acid, vinylpyridines, 1-vinylimidazole and 2-hydroxyethyl methacrylate. Virtual libraries can exceed 60–70 monomers.

### Methods

| Choice | What the field does | Advice |
|---|---|---|
| Semi-empirical | AM1 and PM3 are the two most common in MIP work (Nicholls 2021) | Use GFN2-xTB. It includes dispersion and needs no add-on hydrogen-bond correction ([Bannwarth 2019](https://doi.org/10.1021/acs.jctc.8b01176) [Abstract]) |
| DFT functional | B3LYP is frequent, but plain B3LYP lacks dispersion (Suryana 2021). M06-2X and ωB97X-D are the usual upgrades | Always include dispersion. A 55-set benchmark leaves B3LYP off its recommended list and favors ωB97X-V, ωB97X-D3 and similar ([Goerigk 2017](https://doi.org/10.1039/c7cp04913g) [Abstract]) |
| Basis set | Often 6-31G(d) or 6-31G(d,p) | Triple-zeta, such as def2-TZVP, for final energies |
| BSSE (error from small basis sets that exaggerates binding) | Only a few MIP studies correct it (Rajpal 2023) | Use the counterpoise correction |
| Solvent | Usually an implicit continuum such as PCM; sometimes vacuum | Use ALPB in xtb. Remember no real solvent molecules compete |
| GFN2-xTB in MIP design | New. I found a 2026 screening study ([Senemoğlu 2026](https://doi.org/10.3390/polym18212699) [Abstract]) and a 2025 one using "extended tight binding" ([Carneiro 2025](https://doi.org/10.1021/acsomega.5c03148) [Abstract]) | Good precedent to cite |

### Do computed binding energies predict real performance?

**Evidence for:**

- [Piletsky 2001](https://doi.org/10.1039/b102426b) [Abstract]: "good correlation" between modeling and chromatography for ephedrine polymers.
- [Wu 2003](https://doi.org/10.1039/b212731h) [Abstract]: higher computed binding energy went with stronger column retention in two monomer systems.
- [Nantasenamat 2007](https://doi.org/10.1016/j.bios.2007.01.017) [Abstract]: models predicted imprinting factor with correlations of 0.71–0.84. However, *solvent descriptors alone* also did well, so binding energy was not the whole story.
- One atenolol study in Suryana 2021: itaconic acid beat methacrylic acid by only 0.5 kcal/mol, yet its imprinting factor was 11.0 vs 1.9.

**Evidence against:**

- [Visentin 2026](https://doi.org/10.3390/molecules31234234) [Full]: 76 polymer–drug pairs with proper held-out testing. Interaction energy helped for 4-vinylpyridine (R² = 0.50), was uncertain for HEMA (0.15), and had **no predictive value for methacrylic acid**. These were non-imprinted polymers in water, so it is a related test, not a direct one.
- Rajpal 2023: most studies report a positive link, but some find it holds for binding *capacity* and not *specificity*. Specificity is what this project needs.
- [Shoravi 2014](https://doi.org/10.3390/ijms150610622) [Full]: in simulated mixtures, the template touched methacrylic acid only about 9% of the time. The crosslinker EGDMA dominated. A 1:1 pair calculation misses this completely.
- [Golker 2014](https://doi.org/10.3390/ijms151120572) [Full]: the title says it, "A Functional Monomer Is Not Enough".
- Suryana 2021 bases its positive verdict on studies that "succeeded". That invites publication bias [Mine].

**Fair summary for the proposal:** computed binding energy is a reasonable way to drop bad monomers. It is not a proven way to rank close ones, and it is weakest on selectivity.

## 4. Laptop screen with xtb, CREST and Psi4

### The chemistry to understand first

| | Menthone | Menthol |
|---|---|---|
| Polar group | Ketone, C=O | Alcohol, O–H |
| Hydrogen-bond acceptor | Yes | Yes |
| Hydrogen-bond donor | **No** | **Yes** |
| Vapor pressure (PubChem [Page]) | 0.27 mmHg | 0.064 mmHg |

What follows [Mine]:

- **Monomers must donate.** Acids, amides, phenols and alcohols can grip menthone's C=O. 4-Vinylpyridine cannot, since it only accepts.
- **Monomers that both donate and accept can favor menthol**, which can form two hydrogen bonds where menthone forms one. The test screen below shows this for acrylamide, less so for the acids.
- **The best selective monomer is a strong donor with little acceptor character**, or one that ignores polarity and relies on shape.
- **One chemical trick favors ketones:** amines can bond reversibly to a C=O and cannot do so with menthol's O–H. Hussain 2016 used allylamine for formaldehyde. Menthone's C=O is crowded, so this could be slow or fail. Treat it as an idea, not a plan.
- **Compare vapors at equal ppm.** Saturated menthone is about 355 ppm and menthol about 84 ppm. Sniffing headspace over each pure compound would give menthone a fourfold head start.

### What to run

Install (this took about 1 minute here):

```bash
conda create -n screen -c conda-forge xtb crest rdkit
conda create -n dft -c conda-forge psi4 dftd3-python python=3.12
```

Set up each terminal session:

```bash
ulimit -s unlimited
export OMP_STACKSIZE=2G
export OMP_NUM_THREADS=1      # one thread per small job; run several jobs side by side
```

For each monomer M and each template T (menthone, menthol):

```bash
# 1. Lowest-energy shape of each molecule alone (do this for every molecule)
crest menthone.xyz --gfn2 --alpb toluene --T 4        # writes crest_best.xyz

# 2. Tight optimization plus free energy of each molecule alone
xtb menthone.xyz --gfn 2 --ohess tight --alpb toluene

# 3a. Fast search for the best pair (automated docking; writes best.xyz)
xtb dock menthone.xyz MAA.xyz --gfn 2 --alpb toluene
# 3b. Slower, more thorough search, for the top 3 monomers only
crest pair.xyz --gfn2 --alpb toluene --nci --T 4

# 4. Tight optimization plus free energy of the best pair
xtb best.xyz --gfn 2 --ohess tight --alpb toluene
```

Then compute, in kcal/mol: `ΔE = 627.51 × (E_pair − E_T − E_M)` using "TOTAL ENERGY", and ΔG the same way using "TOTAL FREE ENERGY".

Final check on the top monomers with Psi4 (`python check.py`):

```python
import psi4
psi4.set_num_threads(4); psi4.set_memory("6 GB")
pair = psi4.geometry("""
0 1
<menthone atoms>
--
0 1
<monomer atoms>
units angstrom
""")
psi4.set_options({"basis": "def2-tzvp", "scf_type": "df"})
e = psi4.energy("wb97x-d3bj", bsse_type="cp", molecule=pair)   # counterpoise-corrected
print(psi4.variable("CP-CORRECTED INTERACTION ENERGY") * 627.51)
```

The Psi4 number is an *interaction* energy in vacuum for frozen shapes. Compare it with an xtb number computed the same way, not with the ΔE above.

Also run for every monomer: itself with itself, and itself with **water**. Both compete with menthone.

Documentation checked [Page]: [xtb docking](https://xtb-docs.readthedocs.io/en/latest/xtb_docking.html), [xtb solvation](https://xtb-docs.readthedocs.io/en/latest/gbsa.html), [xtb setup](https://xtb-docs.readthedocs.io/en/latest/setup.html), [CREST pair mode](https://crest-lab.github.io/crest-docs/page/examples/example_3.html), [Psi4 counterpoise](https://psicode.org/psi4manual/master/nbody.html).

### Measured run times [Measured here]

Machine: 4 virtual cores of an Intel Xeon at 2.1 GHz, 15 GB memory, xtb 6.8.0, CREST 3.0.2, Psi4 1.11. Other jobs kept it fully loaded, so an idle laptop should be faster.

| Step | Time |
|---|---|
| xtb tight optimization of menthone (29 atoms), **1 thread** | 0.4 s |
| Same job, **4 threads** on the busy machine | 23–30 s |
| 32 starting positions for one terpene–monomer pair, my own script, 1 thread | About 1 to 2 min of processor time |
| CREST `--quick` on menthone alone, 2 threads | 6 min 46 s |
| CREST `--quick` on menthol alone, 2 threads | 8 min 4 s |
| CREST `--nci` on menthone + methacrylic acid, 4 threads | Stopped unfinished after 10 min |
| `xtb dock`, same pair, default settings, 1 thread | 2 min 3 s. After a final tight optimization it gave the same answer as my script (−11.1 kcal/mol) |
| Psi4 B3LYP-D3BJ/def2-SVP with counterpoise, same pair (41 atoms), 4 threads | 15.5 min |
| Psi4 B97-D3BJ/def2-SVP with counterpoise, same pair, 2 threads | 10.9 min |

What I expect from this [Mine]: 10 monomers × 2 templates takes under an hour with xtb, and an overnight run with CREST. I did not time Psi4 with def2-TZVP. Expect it to be several times slower than def2-SVP, so limit it to 3–5 pairs.

Two warnings: `xtb dock` in the GitHub build of version 6.7.1 crashed here, so use the conda version. Counterpoise also matters: for menthone + methacrylic acid, B3LYP-D3BJ/def2-SVP gave −17.2 kcal/mol without it and −12.1 with it.

### Preliminary test screen [Measured here]

**This is a trial of the method, not a result to cite as a finding.** GFN2-xTB with implicit toluene, best of 32 to 80 starting positions per pair, one monomer at a time. Units are kcal/mol. More negative ΔE means stronger binding.

| Monomer | ΔE menthone | ΔE menthol | Menthol advantage | ΔG menthone | ΔG menthol | ΔE water |
|---|---|---|---|---|---|---|
| 2-(Trifluoromethyl)acrylic acid | −13.0 | −12.9 | −0.1 | +0.1 | +0.3 | −10.6 |
| 3-Aminophenylboronic acid | −11.9 | −12.1 | +0.2 | +2.2 | +2.2 | −7.7 |
| 4-Vinylbenzoic acid | −11.3 | −12.1 | +0.8 | +1.7 | +1.8 | −9.7 |
| Methacrylic acid | −11.2 | −11.8 | +0.7 | +1.2 | +1.2 | −9.7 |
| 4-Vinylphenol | −9.9 | −9.6 | −0.3 | +3.5 | +3.5 | −7.1 |
| 2-Hydroxyethyl methacrylate (HEMA) | −9.6 | −11.0 | +1.4 | +3.8 | +2.7 | −7.0 |
| Acrylamide | −8.8 | −10.9 | **+2.1** | +3.4 | +2.1 | −9.2 |
| 4-Vinylpyridine | −8.1 | −8.5 | +0.4 | +4.6 | +4.1 | −6.5 |
| EGDMA (crosslinker) | −8.1 | −9.6 | +1.5 | +5.0 | +4.5 | −7.0 |
| Styrene | −7.7 | −8.2 | +0.5 | +5.2 | +5.1 | −3.8 |

How to read it:

- **Selectivity is mostly unresolved.** Differences under about 1 to 2 kcal/mol are noise at this level. Acrylamide stands out most, and it favors menthol. HEMA and EGDMA lean the same way.
- **Strength is clearer.** Acids bind menthone about 3 kcal/mol better than styrene or 4-vinylpyridine. That agrees with Zhang 2014 on methacrylic acid beating acrylamide. It differs on 4-vinylbenzoic acid, which ties with methacrylic acid here.
- **Water competes.** It binds the acids nearly as strongly as menthone does.
- **Monomers prefer each other.** Methacrylic acid pairs with itself at −16.6, against −11.2 with menthone. A 1:1 score ignores this.
- **ΔG is zero or positive for menthone with every monomer.** Single contacts are weak. Real binding has to come from many contacts in a shaped cavity.
- **Some pairs are under-sampled.** With 32 starts, the boronic acid seemed to favor menthone by 1.2 kcal/mol. With 80 starts, that advantage vanished. Its menthol result moved by up to 2.4 kcal/mol between searches, and HEMA's by up to 0.6.
- **A small DFT check agrees that both monomers favor menthol** (B97-D3BJ/def2-SVP, counterpoise, frozen shapes, vacuum). These are interaction energies, so they differ from the table above:

| Pair | DFT | GFN2-xTB, same definition |
|---|---|---|
| Menthone + methacrylic acid | −11.0 | −11.4 |
| Menthol + methacrylic acid | −12.5 | −12.4 |
| Menthone + acrylamide | −8.4 | −9.7 |
| Menthol + acrylamide | −10.4 | −10.9 |

### How large is the error?

- For realistic host–guest complexes, the *best* DFT recipes miss binding free energy by about 2.4 kcal/mol on average, and *relative* values for one host by 1.2. Two of 13 pairs came out in the wrong order ([Sure 2015](https://doi.org/10.1021/acs.jctc.5b00296) [Abstract]).
- Semi-empirical methods "require improvements" for off-equilibrium contacts, per a 2025 benchmark ([Puleva 2025](https://doi.org/10.1038/s41467-025-63587-9) [Abstract]).
- At room temperature, 1 kcal/mol is a factor of 5.4 in binding strength, and 1.4 is a factor of 10 [Mine].

**Consequence:** sort monomers into groups (strong, medium, weak; menthone-leaning, neutral, menthol-leaning). Do not publish a 1-to-10 ranking. First check that the method reproduces a known result, such as Zhang's methacrylic acid over acrylamide.

### Common mistakes

1. **Trusting one starting position.** For the same pair, the best and worst of 32 starts differed by 4 to 12 kcal/mol here. Use at least 30, or use docking or CREST.
2. **Using the wrong shape for the separate molecules.** I made this mistake here. My first isolated menthol was 1.5 kcal/mol above its lowest shape, which made *every* monomer except two look menthol-selective. The numbers did not add up, and a CREST run on menthol alone confirmed the cause. The table above is corrected. Always run CREST on each separate molecule first, and use the same method, solvent and settings as for the pair.
3. **Mixing up ΔE and ΔG.** ΔE looks impressive (−11). ΔG is near zero or positive because pairing costs entropy.
4. **Wrong mirror image.** Use (−)-menthone (2S,5R) and (−)-menthol (1R,2S,5R), and check with RDKit. Natural menthone also converts partly to isomenthone.
5. **Using too many threads.** On small molecules it can slow xtb down badly (see timings).
6. **Reporting false precision.** Round to 0.5 kcal/mol at most.
7. **Ignoring crosslinker, water and monomer self-pairing.**
8. **Checking only the winner.** Decide in advance to test a predicted loser too.

## 5. QCM basics and what signal to expect

### Sauerbrey equation

A QCM is a quartz disk that vibrates at a fixed frequency. Added mass lowers it:

Δf = −C_f × Δm, with C_f = 2f₀² / √(ρ_q μ_q)

For f₀ = 5 MHz, ρ_q = 2.648 g/cm³ and μ_q = 2.947 × 10¹¹ g/(cm·s²):

C_f = 2 × (5 × 10⁶)² / √(2.648 × 2.947 × 10¹¹) = 5.66 × 10⁷ Hz·cm²/g = **56.6 Hz per µg/cm²** [Mine]

This matches the [QCM200 manual](https://www.thinksrs.com/downloads/pdfs/manuals/QCM200m.pdf) [Page]. So 1 Hz = 17.7 ng/cm². At 10 MHz the constant is four times larger (226 Hz per µg/cm²). It holds only for thin, stiff, even films. Original paper: Sauerbrey 1959, [10.1007/BF01337937](https://doi.org/10.1007/BF01337937) (record only; not read).

### What menthone signal is plausible? [Mine]

| Scenario | Calculation | Shift at 5 MHz |
|---|---|---|
| One packed layer of menthone on flat gold (0.5 nm² each, assumed) | 51 ng/cm² | 2.9 Hz |
| 200 nm film (1.1 g/cm³ assumed), **every site full**, using Zhang's 47.84 µmol/g | 22 µg/cm² film × 0.74% = 0.16 µg/cm² | **9.2 Hz** |
| Same film at 25 ppm, scaled from Iqbal's limonene calibration (6.92 Hz at 25 ppm, 40 nm, 10 MHz) | × 5 for thickness, ÷ 4 for frequency | 8.7 Hz |
| Same film at 1 ppm | linear scaling | 0.35 Hz |
| Same film at 10 ppb | linear scaling | 0.003 Hz |

- **At 10 MHz, which report 06 recommends, every shift is four times larger:** about 35 Hz at 25 ppm and 14 Hz at 10 ppm. Report 06 suggests distrusting single readings under about 20 to 25 Hz on the low-cost analyzer, so plan on 20 ppm or more until you have measured your own noise.
- At 5 MHz, with 1 Hz noise and a signal-to-noise rule of 3, the limit is about **9 ppm**. Menthone is less volatile than limonene (0.27 vs 1.55 mmHg), so it may stick several times better. That does not close the gap to ppb.
- The rows assume Iqbal's "normalized response" means per 40 nm of film. The paper says this for a figure and not for the table.
- Iqbal's herb signals (up to 1,183 Hz) are far larger than its own calibration table implies. I could not reconcile them, so I used the calibration.
- For comparison, mint compounds in breath after a peppermint capsule are in the "10s of ppb" ([Rahman 2025](https://doi.org/10.3390/s25226839) [Full]). Skin levels before a seizure are unknown (report 01).

**So a bare 5 MHz MIP-QCM will probably not see menthone on skin.** It would need a preconcentrator (collect for minutes, then heat-release), a higher-frequency crystal, or both. Phase 4 can still test *selectivity* honestly at around 20 ppm, the level report 06 plans for.

### Noise and drift

| Source | Size | Reference |
|---|---|---|
| QCM200 display resolution | 0.1 Hz (1 s), 0.01 Hz (10 s) | Manual [Page] |
| Real oscillator noise in a MIP gas sensor | 1 Hz (10 MHz) | Hussain 2016 [Full] |
| Temperature, 5 MHz crystal in air | 1–3 Hz per °C, before any film effect | Manual [Page] |
| **Humidity, methacrylic acid MIP** | **Almost 1,400 Hz** between 50% humidity and dry air (10 MHz) | Hussain 2016 [Full] |
| Humidity, styrene/divinylbenzene MIP | Up to 40–60 Hz (10 MHz) | Iqbal 2010 [Full] |

### Why humidity matters so much

- Air at 25 °C and 50% humidity holds about 15,700 ppm of water [Mine]. That is over a thousand times more than 10 ppm of menthone.
- Averaged over the range, 1,400 Hz per 50% is 28 Hz per 1% humidity. A 1% change would hide a few-Hz menthone signal. (Real films are not perfectly linear.)
- Hussain's film could not work at 50% humidity because water filled its surface. Switching to allylamine and nanoparticles restored it.
- Skin gas is humid, so this affects the wearable idea directly, not only the lab test.

**Practical fixes for Phase 4:**

1. Run in dry nitrogen or dry air first. Then repeat at a fixed 50% humidity.
2. Coat a second crystal with the non-imprinted blank and report the *difference*.
3. Prefer styrene/divinylbenzene films with only a little acid.
4. Log humidity and temperature with every reading. Hold temperature within 0.1 °C if possible.
5. Report imprinting factor (MIP ÷ blank) and selectivity (menthone ÷ menthol at equal ppm).

## Recommended monomer shortlist

| Priority | Monomer | Why include it | Concern |
|---|---|---|---|
| 1 | **Methacrylic acid** | The only monomer with both a published menthone MIP and a menthol MIP-QCM. Cheap. The benchmark | Little or no menthone preference expected; pairs with itself; very humidity-sensitive |
| 2 | **2-(Trifluoromethyl)acrylic acid** | Bound menthone most strongly in the test screen, about equal to menthol | Costlier; binds water strongly |
| 3 | **4-Vinylphenol** | Donor with a weak acceptor. Bound menthone and menthol about equally | Check availability and stability |
| 4 | **Styrene + divinylbenzene** (no polar monomer) | The only chemistry with proven terpene sensing in air and lower humidity effect | Weak binding; selectivity by shape only |
| 5, **computer only** | **Acrylamide** | Was in Zhang's screen. Clearest predicted **loser** for menthone selectivity (favors menthol by 2.1 kcal/mol), so it makes the prediction testable | May cause cancer and genetic defects. Report 06 rules it out for school use |
| 6, **computer only** | **4-Vinylpyridine** | Negative control: cannot hydrogen-bond to menthone | Toxic if inhaled, corrosive. Report 06 rules it out for school use |
| Optional | 4-Vinylbenzoic acid, 2-hydroxyethyl methacrylate, 3-aminophenylboronic acid | The first two are common in screens. The third bound both molecules about equally here | The boronic acid was used for a 2026 *menthol* MIP ([Xu 2026](https://doi.org/10.1016/j.foodres.2026.120241) [Abstract]), which argues against menthone selectivity. It also needs a different polymerization |

Screen all six by computer. Only make polymers from ones a safety reviewer approves. If a predicted loser is wanted in the lab, 2-hydroxyethyl methacrylate (HEMA) is a candidate that avoids acrylamide: it favored menthol by 1.4 kcal/mol here, a weaker contrast. Check its safety data sheet too.

Use EGDMA and divinylbenzene as crosslinkers, and include both in the screen as if they were monomers. The trial screen used toluene. If the lab uses ethyl acetate, as report 06 suggests, rerun with `--alpb ethylacetate`.

**If only two coatings can be made in Phase 4:** methacrylic acid/EGDMA (best documented) and styrene/divinylbenzene (best in air), each with a blank.

## Corrections needed in the draft

| Draft claim | Problem | Safer wording |
|---|---|---|
| "Menthol MIP-QCM detected L-menthol at 200 ppb (Percival et al., 2001)" | True only in **liquid**. Readers will assume air | "A menthol-imprinted QCM detected L-menthol at 200 ppb in liquid (Percival et al., 2001)" |
| "Terpene MIP-QCM array, ppm-level in air (Iqbal et al., 2010)" | Correct but generous | "A six-channel imprinted QCM array detected terpenes at about 20 ppm and above in dry air (Iqbal et al., 2010). Menthone was not tested" |
| Any claim that a menthone MIP, or computer screening for one, is new | Zhang 2014 did both | "Building on a 2014 menthone-imprinted polymer (Zhang et al.), we test whether a wider, selectivity-focused screen predicts real performance" |
| "Rank candidate monomers by computed binding to menthone vs menthol" | Fine as a goal, but most differences are likely to be smaller than the error of the method | Rank by menthone binding **minus** competitors (menthol, water, monomer self-pairing), and state the error bar |
| Implied wearable use of a MIP-QCM on skin | Expected signal is far below noise at ppb levels, and sweat is humid | "Phase 4 is a laboratory selectivity test at ppm levels, not a skin test" |

## UNVERIFIED items

- [ ] The test screen in section 4. It is one method, one monomer at a time, with uneven sampling. HEMA and EGDMA shapes were not checked with CREST
- [ ] `crest --nci` on a pair: command checked against the documentation, but no run finished here. The ωB97X-D3BJ/def2-TZVP Psi4 snippet was not run at that level either
- [ ] Zhang 2014 and Ren 2013: full texts (the journal site showed a bot check). Needed: solvent, crosslinker, whether menthol was a competitor. No DOI found. Zhang record: [CNKI GZSP201402026](https://oversea.cnki.net/kcms/detail/detail.aspx?dbcode=CJFD&filename=GZSP201402026)
- [ ] Chang 1991: the 2 ppm menthone vapor threshold, and all other details of the Karube papers
- [ ] Percival 2001: full text. The 1:4:20:50 recipe comes from a review, and "ppb" is presumably by mass in liquid
- [ ] Kikuchi 2006: concentrations, crosslinker and frequency shifts. Open access, but the site blocked automated access
- [ ] Hedin-Dahlström 2004, Völkle 2022 and Ji 1999: details from search excerpts only
- [ ] Teixeira 2024: menthone detection limit. The open PDF at NOVA Lisbon did not download
- [ ] Kueh 2008 thesis (Waikato) on imprinting "small, poorly functionalised" terpenes, menthol included. Only the abstract opened. **Worth reading**, since it may describe failures
- [ ] Whether anyone has published a menthone MIP *gas sensor* in a database I could not search
- [ ] Any menthone concentration on human skin (also open in report 01)
- [ ] Prices, purity and school purchasing rules for 4-vinylphenol and 2-(trifluoromethyl)acrylic acid

## Source list

| Source | DOI or link | Opened as |
|---|---|---|
| Bannwarth C et al. 2019, *J Chem Theory Comput* 15:1652 | [10.1021/acs.jctc.8b01176](https://doi.org/10.1021/acs.jctc.8b01176) | Abstract |
| Carneiro LM et al. 2025, *ACS Omega* 10:33220 | [10.1021/acsomega.5c03148](https://doi.org/10.1021/acsomega.5c03148) | Abstract |
| Chang S et al. 1991, *Biosens Bioelectron* 6:9 | [10.1016/0956-5663(91)85002-E](https://doi.org/10.1016/0956-5663(91)85002-E) | Index |
| Chang S et al. 1991, *Anal Chim Acta* 249:323 | [10.1016/S0003-2670(00)83003-2](https://doi.org/10.1016/S0003-2670(00)83003-2) | Index |
| Cowen T, Karim K, Piletsky S 2016, *Anal Chim Acta* 936:62 | [10.1016/j.aca.2016.07.027](https://doi.org/10.1016/j.aca.2016.07.027) | Abstract |
| Cowen T, Cheffena M 2022, *Int J Mol Sci* 23:9642 | [10.3390/ijms23179642](https://doi.org/10.3390/ijms23179642) | Full |
| Ghatak B et al. 2019, *IEEE ISOEN* | [10.1109/ISOEN.2019.8823318](https://doi.org/10.1109/ISOEN.2019.8823318) | Abstract |
| Goerigk L et al. 2017, *Phys Chem Chem Phys* 19:32184 | [10.1039/c7cp04913g](https://doi.org/10.1039/c7cp04913g) | Abstract |
| Golker K et al. 2014, *Int J Mol Sci* 15:20572 | [10.3390/ijms151120572](https://doi.org/10.3390/ijms151120572) | Full |
| Gruber T et al. 2011, *CrystEngComm* 13:1422 | [10.1039/c0ce00696c](https://doi.org/10.1039/c0ce00696c) | Abstract |
| Hedin-Dahlström J et al. 2004, *Tetrahedron: Asymmetry* 15:2431 | [10.1016/j.tetasy.2004.06.002](https://doi.org/10.1016/j.tetasy.2004.06.002) | Index |
| Hori K et al. 2020, *ECS J Solid State Sci Technol* 9:104007 | [10.1149/2162-8777/abc1f4](https://doi.org/10.1149/2162-8777/abc1f4) | Abstract |
| Hu Z et al. 2025, *Adv Healthc Mater* 14:e2500764 | [10.1002/adhm.202500764](https://doi.org/10.1002/adhm.202500764) | Abstract |
| Hussain M et al. 2016, *Sensors* 16:1011 | [10.3390/s16071011](https://doi.org/10.3390/s16071011) | Full |
| Iqbal N et al. 2010, *Sensors* 10:6361 | [10.3390/s100706361](https://doi.org/10.3390/s100706361) | Full |
| Ji HS et al. 1999, *Anal Chim Acta* 390:93 | [10.1016/S0003-2670(99)00258-5](https://doi.org/10.1016/S0003-2670(99)00258-5) | Index |
| Jung J, Lee SP 2012, *J Sens Sci Technol* 21:345 | [10.5369/JSST.2012.21.5.345](https://doi.org/10.5369/JSST.2012.21.5.345) | Abstract |
| Kikuchi M et al. 2006, *Sci Technol Adv Mater* 7:156 | [10.1016/j.stam.2005.12.004](https://doi.org/10.1016/j.stam.2005.12.004) | Abstract |
| Kueh ASH 2008, thesis, University of Waikato | [hdl.handle.net/10289/2264](https://hdl.handle.net/10289/2264) | Abstract |
| Liu Z et al. 2021, *Polymers* 13:2657 | [10.3390/polym13162657](https://doi.org/10.3390/polym13162657) | Full |
| Macagnano A et al. 2024, *Nanomaterials* 14:1123 | [10.3390/nano14131123](https://doi.org/10.3390/nano14131123) | Full |
| Mugeri M et al. 2026, *Results Chem* 25:103253 | [10.1016/j.rechem.2026.103253](https://doi.org/10.1016/j.rechem.2026.103253) | Abstract |
| Nantasenamat C et al. 2007, *Biosens Bioelectron* 22:3309 | [10.1016/j.bios.2007.01.017](https://doi.org/10.1016/j.bios.2007.01.017) | Abstract |
| Nicholls IA et al. 2021, *Polymers* 13:2841 | [10.3390/polym13172841](https://doi.org/10.3390/polym13172841) | Full |
| Okur S et al. 2021, *Chemosensors* 9:31 | [10.3390/chemosensors9020031](https://doi.org/10.3390/chemosensors9020031) | Abstract |
| Percival CJ et al. 2001, *Anal Chem* 73:4225 | [10.1021/ac0155198](https://doi.org/10.1021/ac0155198) | Abstract |
| Piletsky SA et al. 2001, *Analyst* 126:1826 | [10.1039/b102426b](https://doi.org/10.1039/b102426b) | Abstract |
| Plett C, Grimme S 2023, *Angew Chem Int Ed* 62:e202214477 | [10.1002/anie.202214477](https://doi.org/10.1002/anie.202214477) | Abstract |
| Pracht P et al. 2024, *J Chem Phys* 160:114110 | [10.1063/5.0197592](https://doi.org/10.1063/5.0197592) | Abstract |
| Puleva M et al. 2025, *Nat Commun* 16:8583 | [10.1038/s41467-025-63587-9](https://doi.org/10.1038/s41467-025-63587-9) | Abstract |
| Rahman et al. 2025, *Sensors* 25:6839 | [10.3390/s25226839](https://doi.org/10.3390/s25226839) | Full |
| Rajpal S et al. 2023, *Int J Mol Sci* 24:6785 | [10.3390/ijms24076785](https://doi.org/10.3390/ijms24076785) | Full |
| Ren S et al. 2013, *Modern Food Sci Technol* (menthyl acetate MIP) | [OpenAlex W2358511864](https://openalex.org/W2358511864) | Abstract |
| Senemoğlu Y, Altan A 2026, *Polymers* 18:2699 | [10.3390/polym18212699](https://doi.org/10.3390/polym18212699) | Abstract |
| Shoravi S et al. 2014, *Int J Mol Sci* 15:10622 | [10.3390/ijms150610622](https://doi.org/10.3390/ijms150610622) | Full |
| Smith DGA et al. 2020, *J Chem Phys* 152:184108 (Psi4) | [10.1063/5.0006002](https://doi.org/10.1063/5.0006002) | Abstract |
| SRS QCM200 manual | [PDF](https://www.thinksrs.com/downloads/pdfs/manuals/QCM200m.pdf) | Page |
| Sure R, Grimme S 2015, *J Chem Theory Comput* 11:3785 | [10.1021/acs.jctc.5b00296](https://doi.org/10.1021/acs.jctc.5b00296) | Abstract |
| Suryana S et al. 2021, *Molecules* 26:1891 | [10.3390/molecules26071891](https://doi.org/10.3390/molecules26071891) | Full |
| Teixeira GDG et al. 2024, *Sens Actuators B* 411:135726 | [10.1016/j.snb.2024.135726](https://doi.org/10.1016/j.snb.2024.135726) | Abstract |
| Visentin et al. 2026, *Molecules* 31:4234 | [10.3390/molecules31234234](https://doi.org/10.3390/molecules31234234) | Full |
| Völkle J et al. 2022, *Sens Actuators B* 356:131293 | [10.1016/j.snb.2021.131293](https://doi.org/10.1016/j.snb.2021.131293) | Index |
| Wu L et al. 2003, *Analyst* 128:944 | [10.1039/b212731h](https://doi.org/10.1039/b212731h) | Abstract |
| Xu J et al. 2026, *Food Res Int* 243:120241 | [10.1016/j.foodres.2026.120241](https://doi.org/10.1016/j.foodres.2026.120241) | Abstract |
| Yavuzer E et al. 2024, *Acta Aliment* 53:474 | [10.1556/066.2024.00117](https://doi.org/10.1556/066.2024.00117) | Abstract |
| Zhang W et al. 2014, *Modern Food Sci Technol* 30(2) (menthone MIP) | [CNKI record](https://oversea.cnki.net/kcms/detail/detail.aspx?dbcode=CJFD&filename=GZSP201402026) | Abstract, through OpenAlex |
| PubChem: menthone, menthol, limonene | [26447](https://pubchem.ncbi.nlm.nih.gov/compound/26447), [1254](https://pubchem.ncbi.nlm.nih.gov/compound/1254), [22311](https://pubchem.ncbi.nlm.nih.gov/compound/22311) | Page |
