# 03. Predicting seizures from EEG in patients the model has never seen

Accessed 2026-12-22 for every source, unless noted.

## Five-line summary

1. **The target (AUC above 0.80 with under 0.15 false alarms/h on unseen patients) is not realistic.** Credible scalp or wearable EEG results with no data from the test patient have an AUC of about 0.48 to 0.74.
2. The closest test of the exact target is a 2026 preprint on CHB-MIT. At 0.15 false alarms/h, its models warned before 5.4% of seizures. A random alarm would catch 7.2%.
3. Higher claims exist (AUC 0.88 to 0.95), but each one I checked is unreplicated, uses selected interictal data, or has internal problems. I would not build the proposal on them.
4. Four draft claims need rewording: Cook, Kaggle, Stirling and Shafiezadeh. The Shafiezadeh and Stirling wordings are misleading as written.
5. Best plan: use SeizeIT2 (125 patients, free, two-channel behind-the-ear EEG plus ECG) as the main dataset, CHB-MIT as a comparison, and make "significantly better than chance on unseen patients" the primary goal.

## How to read the source labels

| Label | Meaning |
|---|---|
| **[Full]** | I opened the full text |
| **[Abstract]** | I opened the abstract or database record only |
| **[Page]** | I opened the official dataset page, README or files |
| **[Index]** | Seen only in search-engine excerpts. Treat as **UNVERIFIED** |

**Terms.** *Detection* finds a seizure that has started. *Prediction* warns before it starts. This file covers prediction. *Preictal* means shortly before a seizure, and *interictal* means far from any seizure. *AUC* is 0.5 for guessing and 1.0 for perfect ranking. *LOPO* (leave-one-patient-out) trains on all patients but one and tests on that one.

## 1. Checking the four cited studies

### 1a. Cook et al. 2013 (NeuroVista implant) [Abstract]

Cook MJ, O'Brien TJ, Berkovic SF, et al. "Prediction of seizure likelihood with a long-term, implanted seizure advisory system in patients with drug-resistant epilepsy: a first-in-man study." *Lancet Neurology* 2013;12(6):563-571. DOI [10.1016/S1474-4422(13)70075-9](https://doi.org/10.1016/S1474-4422(13)70075-9).

- 15 people were implanted at three Melbourne centers.
- 11 of 15 met the "enabling criteria": sensitivity above 65% for high-likelihood warnings, and better than chance. Their sensitivities were 65% to 100%.
- **This was a gate at the end of the data-collection phase**, before patients received live warnings. It is not the live result.
- Each algorithm was tuned to its own patient, using electrodes inside the skull.
- There were 11 device-related adverse events within four months, two of them serious.

### 1b. Kuhlmann et al. 2018 (Kaggle contest) [Full]

Kuhlmann L, Karoly P, Freestone DR, et al. "Epilepsyecosystem.org: crowd-sourcing reproducible seizure prediction with long-term human intracranial EEG." *Brain* 2018;141(9):2619-2630. DOI [10.1093/brain/awy210](https://doi.org/10.1093/brain/awy210).

| Winning team's score | AUC |
|---|---|
| Public leaderboard (30% of test data) | 0.853 |
| Private leaderboard (70% of test data), the "0.81" | 0.807 |
| Later held-out data from the same patients | 0.753 |

- The contest had **three patients**, all with intracranial EEG. Models were trained and tested on the same people.
- The best held-out score from any team was 0.766.
- A predictor using **only the time of day** scored 0.743 on held-out data, close to the best EEG models. This baseline matters.

### 1c. Stirling et al. 2021 (smartwatch) [Full]

Stirling RE, Grayden DB, D'Souza W, et al. "Forecasting Seizure Likelihood With Wearable Technology." *Frontiers in Neurology* 2021;12:704060. DOI [10.3389/fneur.2021.704060](https://doi.org/10.3389/fneur.2021.704060).

| | People | Hourly AUC (SD) | Daily AUC (SD) |
|---|---|---|---|
| Test | 11 | 0.74 (0.10) | 0.66 (0.11) |
| Held-out | 8 **of the same 11** | 0.68 (0.18) | 0.59 (0.16) |

- "Held-out" means later dates, not new people. Models were personal and retrained weekly.
- Inputs were heart rate, sleep, steps and seizure-diary cycles. **No EEG was used.** Seizures were self-reported.

### 1d. Shafiezadeh et al. 2024 (review of cross-patient methods) [Full, accepted manuscript]

Shafiezadeh S, Duma GM, Pozza M, Testolin A. "A systematic review of cross-patient approaches for EEG epileptic seizure prediction." *Journal of Neural Engineering* 2024;21(6). DOI [10.1088/1741-2552/ad9682](https://doi.org/10.1088/1741-2552/ad9682).

- The authors assessed 534 papers and kept 21 that tested on unseen patients. They excluded 513 (270 with simple random splits, 243 with random cross-validation).
- 513/534 = 96.1% (my arithmetic). So **96% did not test on unseen patients**.
- That is not the same as "96% are leaky". The review says random splitting *can* leak, and its excluded group includes patient-specific studies, which are not automatically leaky.
- It covers non-invasive EEG only, searched to 1 April 2024.
- Its conclusion helps the proposal's argument: every cross-patient method did worse than patient-dependent ones, and none reliably predicts seizures in unseen patients.

## 2. Best results on unseen patients

### 2a. Nothing from the test patient used in training

"Balanced" means the test set was evened out between preictal and interictal. That hides the real false-alarm burden.

| Study | Data and split | Result | Main caution |
|---|---|---|---|
| Gurbaxani 2026 [Full, preprint] | CHB-MIT, LOPO, 22 patients, warning window 30 min | **5.4% sensitivity** (95% CI 1.3 to 10.2) at the 0.15/h threshold; chance is 7.2% | One author, not peer reviewed; simple whole-head features |
| Dana and Ahmed 2026 [Full, arXiv version] | CHB-MIT, LOPO, 24 cases | 72.8% sensitivity at **1.25/h**; chance 44.6%; window AUC 0.487 | About 30 false alarms a day (my arithmetic) |
| Jemal 2024 [Full] | CHB-MIT and Siena, LOPO, 60 min preictal | AUC **0.69** (CHB-MIT) and **0.48** (Siena) | Undersampled 10 s windows |
| CLSP-REQA 2026 [Full] | CHB-MIT and Siena, 5 patient-separate folds | AUC **0.743** and **0.701** | Balanced, window-level; no false alarms/h that a patient would see |
| Shafiezadeh 2024, *Sensors* [Full] | CHB-MIT and a private set, LOPO | Accuracy 53.6% and 45.7% for one network | Balanced, so 50% is guessing |
| Pal Attia 2023 [Full] | Two-channel EEG under the scalp, LOPO, 6 patients | AUC **0.602** (0.430 to 0.729); better than chance in 4 of 6 | Small, but long real-life recordings |
| Yin 2026 [Abstract, preprint] | Temple seizure corpus, 5 folds | 60.7% sensitivity at 0.40/h; partial AUC 0.61 | I could not open the full text, so patient separation is unconfirmed |
| Yang 2026 [Abstract] | **ECG only**, trained on SeizeIT2, tested on SeizeIT2 and Siena | 42.4% and 50.0% sensitivity at a 0.5/h target | Heart signal, not EEG; relevant because SeizeIT2 has both |
| FedCareX 2026 [Full] | SeizeIT2, one hospital held out | 83.1% at 0.38/h, AUC **0.880** | See 2c |
| FedCareX 2026 [Full] | CHB-MIT, one patient held out | 92.8% at 0.22/h, AUC **0.950** | See 2c |

### 2b. Methods that use some data from the test patient

These answer a different question: "can the model adapt to a new patient?" Report them separately.

| Study | What it used from the patient | Result |
|---|---|---|
| Jemal 2024 [Full] | Unlabelled EEG | AUC rose from 0.69 to 0.75 (CHB-MIT) and from 0.48 to 0.61 (Siena) |
| Shafiezadeh 2024, *Sensors* [Full] | One labelled seizure, then two | Accuracy rose from 53.6% to 65.8%, then 69.4% (CHB-MIT, same network, balanced data) |
| Zhang 2025 [Abstract] | Continuous adaptation | 85.0% sensitivity at 0.224/h |
| Gao 2024 [Abstract] | Domain adaptation, **intracranial** | 79.0% at 0.183/h, AUC 0.804 |

Even with adaptation, or with electrodes inside the skull, none of these four reports a rate below 0.15/h. The Shafiezadeh review lists one adaptation study that does (Wu 2022: 95% sensitivity at 0.14/h). I did not open that paper, so do not rely on it yet.

### 2c. High claims to treat with caution

- **FedCareX 2026.** It uses SeizeIT2 and splits by hospital, so it is the strongest-looking result. But interictal data were drawn at 8:1 instead of scoring every recorded hour, it is a single paper, and its AUC is far above the 0.60 found under similar low-channel conditions by Pal Attia. Its false-alarm rates also miss the 0.15/h target.
- **Howsawi 2026 [Full].** Claims 34 of 34 seizures at 0.415/h on four unseen CHB-MIT patients. **The paper does not match the public files.** It lists 73.4 h for chb24, but the file headers total 21.3 h. It gives a minimum gap between seizures of 42.6 min, but chb20 has gaps of 17.1 and 21.1 min. Do not cite it as a benchmark.
- **Meng 2025 (3D-SERESNet) [Full].** Its "patient-independent" result (84.4%, 0.232/h) trained on other seizures from the same patients.
- **Sarvi Zargar 2023 [Full].** Reports 98.4% at 0.029/h after training on one other patient at a time. The setup is unusual, the cohort is tiny (10 patients, one recorded invasively), and it is far out of line with every other study.
- **HP-GNN 2026 [Full].** Patient-separate folds, 89.3% sensitivity, but 0.48 false alarms/h.
- **Tian 2023 and Choi 2022 [Abstracts].** Cross-patient accuracies of 86.2% (CHB-MIT) and 82.9% (private, 8 patients). Accuracy without a false-alarm rate says little about a real alarm.
- **PM-BGAQAN 2027 [Abstract].** Claims 98.1% "subject-independent". I could not check the split.

A 2026 review of 23 studies found only three patient-independent ones and no external validation across datasets (Song 2026 [Abstract]).

## 3. Public scalp and wearable datasets

| | CHB-MIT [Page] | Siena [Page] | SeizeIT2 [Page, Full] | TUSZ (Temple) [Page, Full] |
|---|---|---|---|---|
| People | 24 cases, at most 23 people, mostly children | 14 adults | 125, focal epilepsy | 675, of whom 287 have a seizure |
| Seizures | 198 | 47 | 883 (README says 886) | More than 4,000 |
| Hours | About 983 (my sum) | About 128 | About 11,640 | UNVERIFIED |
| Sampling | 256 Hz | 512 Hz | 250 Hz | Mostly 256 Hz, varies |
| Channels | Mostly 23, scalp 10-20 | 29 (20 for one patient), plus ECG | **2 behind-the-ear**, plus ECG, EMG, motion | About 20 scalp |
| Size | 42.6 GB | 20.3 GB (13.0 GB zipped) | 47.6 GB for EEG only; about 126 GB for all | UNVERIFIED |
| License | ODC-By 1.0 | CC BY 4.0 | CC0 | Signed agreement |
| Access | Open, no login | Open, no login | Open, no login | Email the form; 24 to 48 h stated |
| Good for prediction? | Yes, but small | External test only | **Best fit** | Weak: many short, pruned files |

**Download commands** (from the dataset pages)

- CHB-MIT: `aws s3 sync --no-sign-request s3://physionet-open/chbmit/1.0.0/ DESTINATION`
- Siena: the ZIP link at physionet.org/content/siena-scalp-eeg/1.0.0
- SeizeIT2: `aws s3 sync --no-sign-request s3://openneuro.org/ds005873 DESTINATION`. Add `--exclude "*" --include "*_eeg.*" --include "*_events.tsv"` for EEG only, and use `--dryrun` first. I did not run this filter.
- Temple: isip.piconepress.com/projects/nedc/html/tuh_eeg/

**EPILEPSIAE** has about 300 patients but is not freely available (Ihle 2012 [Abstract]).

### How many seizures are actually usable? (my counts from the annotation files)

I counted *lead* seizures (none in the previous 4 h) that have enough recording beforehand. For CHB-MIT, that means at least 80% of the span from 35 to 5 min before onset. For SeizeIT2, it means at least 35 min of recording.

| | Usable lead seizures | People | Interictal hours at least 4 h from a seizure |
|---|---|---|---|
| CHB-MIT (excluding chb24) | **51** | 21 | 563 |
| SeizeIT2 | **335** | 116 | About 9,566 |

**Caution on the SeizeIT2 count.** Its recordings cannot be placed in time relative to each other, so an earlier seizure just before a recording began would be missed. Requiring 4 h of seizure-free recording before each seizure cuts the count to **168 seizures in 82 people**. That is the safer number to quote, and still three times CHB-MIT.

This is the main reason to prefer SeizeIT2. The Siena files mostly start about two hours before a seizure, so Siena cannot give a trustworthy false-alarm rate.

### Traps in the data

- **chb01 and chb21 are the same person**, recorded 1.5 years apart. Keep them in the same fold.
- **chb24** lacks clock times. **chb12** has no usable lead seizure under the 4 h rule.
- SeizeIT2 dates are replaced with fake ones. You cannot recover the time of day or the gap between recordings, so the 4 h rule only works within one recording.
- SeizeIT2 electrode placement depends on the suspected seizure side. Features must not assume a fixed left and right.
- Hospital patients often have medication reduced, so seizure rates are higher than at home.

### Preictal and interictal definitions

There is no standard. Preictal lengths run from 10 to 90 min, and 30 min is the most common. Interictal usually means at least 1 to 4 h from any seizure, with some studies using up to 12 h (Shafiezadeh review [Full]).

## 4. How results should be evaluated

| Term | Meaning |
|---|---|
| Seizure prediction horizon (SPH) | The gap right after an alarm. It gives time to act. Often 5 min |
| Seizure occurrence period (SOP) | The window after the SPH when the seizure is expected. Often 30 min |
| False prediction rate | False alarms divided by interictal hours |
| Time in warning | Share of time the alarm is on |

An alarm is correct only if the seizure starts inside the SOP. The framework comes from Winterhalder 2003 [Abstract].

### Random predictor

An alarm that fires at random at rate FPR still catches some seizures:

**P = 1 − e^(−FPR × SOP)**

The chance of catching at least *m* of *M* seizures by luck is the upper tail of a binomial distribution with probability P. Snyder 2008 [Full] gives the matching version for time in warning.

**Worked example (my calculation).** With 0.15 false alarms/h and a 0.5 h SOP, P = 1 − e^(−0.075) = 7.2%. For 10 seizures, catching 2 or more by luck has probability 0.16, and 3 or more has 0.031. So 3 of 10 beats chance at the 5% level and 2 of 10 does not.

| False alarms/h | Per day | Chance sensitivity, SOP 30 min | Chance sensitivity, SOP 90 min |
|---|---|---|---|
| 0.15 | 3.6 | 7.2% | 20.1% |
| 0.5 | 12 | 22.1% | 52.8% |
| 1.0 | 24 | 39.3% | 77.7% |

Longer warning windows make luck look like skill. That matters for the 90-minute menthone window.

The Poisson formula is a minimum check. Andrzejak 2026 [Full] shows that a forecaster using no brain signal can look better than this chance level if its alarms reset after each seizure. Also compare against shifted or shuffled seizure times.

### Why leakage inflates results

Windows cut from the same recording look alike. If they land in both training and test sets, the model can recognize the patient or the recording session.

| Same study, two ways of testing | Random or pooled split | Unseen patients |
|---|---|---|
| Jemal 2024, Siena, AUC [Full] | 0.96 | 0.48 |
| Shafiezadeh 2024, CHB-MIT, accuracy [Full] | 82.2% | 53.6% |
| Shafiezadeh 2024, private set, accuracy [Full] | 93.8% | 45.7% |

West 2023 [Abstract] showed that a network with random window splits could "predict" *fake* seizures placed in real EEG. Brookshire 2024 [Abstract] found the same type of inflation across EEG deep-learning studies.

## 5. Few electrodes and wearables

| Study | Device | Tested on new people? | Result |
|---|---|---|---|
| Pal Attia 2023 [Full] | Two-channel under-scalp EEG | Yes | AUC 0.602 |
| Viana 2023 [Abstract] | Two-channel under-scalp EEG | No, personal models | AUC 0.65 to 0.74 |
| FedCareX 2026 [Full] | Two-channel behind-the-ear EEG | Yes, by hospital | AUC 0.880 (see 2c) |
| Meisel 2020 [Abstract] | Wristband, no EEG | Yes, 69 patients | Better than chance in 43% of patients |
| Stirling 2021 [Full] | Smartwatch, no EEG | No | Hourly AUC 0.74, then 0.68 |

I found **no** headband-EEG seizure-prediction result on unseen patients. Fewer electrodes do not rule out prediction, but there is no strong evidence that it works for new users without calibration.

## 6. Is the project target realistic?

**No, for four reasons.**

1. **Evidence.** Credible no-calibration AUCs are about 0.48 to 0.74. The Kaggle winner reached only 0.753 on held-out data, with intracranial electrodes and the same patients.
2. **The target leaves out sensitivity.** A model that never alarms has zero false alarms. Always state sensitivity with the false-alarm rate.
3. **AUC 0.80 would not be enough for the combined goal.** Under a simple bell-curve model with independent 30-min decisions, AUC 0.80 gives about 39% sensitivity at 0.15/h. Reaching 80% sensitivity at 0.15/h would need an AUC near 0.95 (my calculation, a rough guide only).
4. **0.15/h is still 3.6 false alarms a day.** The combined target is under 1 a day.

### Proposed replacement targets

| Level | Target on unseen patients |
|---|---|
| **Primary** | Sensitivity significantly above the matched random predictor at 0.5 false alarms/h, with the 95% interval of the difference above zero |
| **Expected** | Mean per-patient AUC of 0.60 to 0.70, with the interval above 0.50 |
| **Stretch** | AUC of 0.75 |
| **Always report** | Sensitivity at 0.15, 0.5 and 1.0 false alarms/h, with chance level beside each |
| **Secondary** | Gain after calibrating on one seizure from the new patient, reported separately |

A null result is still useful, because Phase 3 can then ask **how good the EEG checkpoint must be** for the two-step rule to work. That question does not depend on hitting an optimistic AUC. This framing is safer than promising 0.80.

## 7. Recommended dataset and protocol

| Choice | Recommendation |
|---|---|
| Main dataset | SeizeIT2: 116 patients with usable lead seizures; behind-the-ear EEG matches a wearable checkpoint |
| Comparison | CHB-MIT with the same pipeline, trained and tested separately because the channels differ |
| Lead seizures | No seizure in the previous 4 h |
| Preictal (SOP) | From 35 to 5 min before onset (30 min long) |
| Horizon (SPH) | 5 min |
| Interictal | At least 4 h from any known seizure. Repeat with 1 h as a check |
| Excluded | Seizures, the last 5 min before onset, and data within 4 h that is not preictal |
| Splits | 5 folds by **person**, with an inner person-level split for tuning. chb01 and chb21 stay together |
| Threshold | Chosen on training patients only, then frozen |
| Normalizing | Use only past data from the test patient, such as the first 60 min |
| Class balance | Balance training data if needed. **Never balance the test set.** Score every eligible hour |
| Features | Band power, line length and simple channel-to-channel measures per minute |
| Models | Logistic regression first, then XGBoost, then one small neural network if time allows |
| Alarm rule | Fixed smoothing and a fixed 30-min refractory period, set before testing |
| Metrics | Event sensitivity, false alarms/h, time in warning, per-patient AUC |
| Statistics | Bootstrap over **patients**; matched random predictor; shifted seizure times as a second null test |
| Baselines | Random predictor; time since recording start; ECG only |
| Link to menthone | Repeat the final scoring with a 90-min window, with its own chance level |

**Before running the final test**, write the choices down and date them (for example, a commit). Open the test folds once.

**Statistical power (my calculation).** With only 51 usable CHB-MIT seizures, a model at 0.15/h must catch at least 8 (16%) to beat chance at the 5% level. With 335 SeizeIT2 seizures, 33 (10%) would be enough; with the stricter 168, it takes 19 (11%). Both figures treat seizures as independent, which is optimistic.

**Laptop plan.** Download one patient, extract features, delete the raw file, and repeat. One-minute features are small enough for logistic regression and XGBoost on an ordinary laptop. Time one patient before committing to all of them. I have not benchmarked this.

## Corrections needed in the draft proposal

| Draft claim | Problem | Safer wording |
|---|---|---|
| "65%+ warning target met in 11 of 15 adults" (Cook 2013) | It was a gate passed before live warnings, using personal intracranial models | "In 11 of 15 implanted adults, patient-specific algorithms passed the study's threshold of over 65% sensitivity before live warnings began" |
| "Kaggle top AUC 0.81" (Kuhlmann 2018) | Three patients, intracranial, same people in training and test; fell to 0.75 | "The winning contest model scored 0.81, then 0.75 on held-out data, for three patients with implanted electrodes it had been trained on" |
| "Hourly AUC 0.74 test, 0.68 held-out" (Stirling 2021) | "Held-out" suggests new people | "Personal smartwatch models reached an hourly AUC of 0.74 in 11 people, and 0.68 on later data from 8 of them" |
| ">96% of studies use leaky splits" (Shafiezadeh 2024) | The review shows they did not test on unseen patients, which is different | "In a 2024 review, 513 of 534 assessed studies (96%) did not test on unseen patients" |
| Target: AUC > 0.80, < 0.15 false alarms/h | Not supported, and gives no sensitivity | See section 6 |

The Freiburg AND/OR claim (about 25% to 43.2% at 0.15/h) matches its abstract (Feldwisch-Drentrup 2010 [Abstract]). That work was **intracranial**, and OR gave 35.2%. It is covered in file 04.

## UNVERIFIED

- [ ] Cook 2013: how many patients entered the live advisory phase, and how well warnings worked there. The paper is paywalled.
- [ ] TUSZ total hours, disk size and recording lengths. One paper says 10,000 h, which looks high for 1,645 sessions.
- [ ] EPILEPSIAE cost and license terms.
- [ ] Yin 2026: whether the folds separate patients.
- [ ] PM-BGAQAN 2027 split method.
- [ ] Wu 2022 result (0.14/h with adaptation), seen only in the Shafiezadeh review's table.
- [ ] Whether FedCareX can be reproduced. I did not find its code or an independent replication.
- [ ] My usable-seizure counts. They come from annotation files with my own scripts and have not been checked by a second person.
- [ ] Howsawi mismatch. I compared the paper with public file headers but did not contact the authors.

## Source list

Every DOI below resolved at doi.org on 2026-12-22.

| Source | DOI | Opened as |
|---|---|---|
| Andrzejak 2026, *Epilepsia* | 10.1002/epi.70158 | Full |
| Bhagubai 2025, SeizeIT2, *Sci Data* | 10.1038/s41597-025-05580-x | Full |
| Brookshire 2024, *Front Neurosci* | 10.3389/fnins.2024.1373515 | Abstract |
| CHB-MIT dataset | 10.13026/C2K01R | Page |
| Chen 2026 (CLSP-REQA), *Front Neuroinform* | 10.3389/fninf.2026.1888743 | Full |
| Choi 2022, *J Pers Med* | 10.3390/jpm12050763 | Abstract |
| Cook 2013, *Lancet Neurol* | 10.1016/S1474-4422(13)70075-9 | Abstract |
| Dana and Ahmed 2026, CARS | 10.1109/cars70730.2026.11826921; arXiv 10.48550/arXiv.2609.35876 | Full (arXiv) |
| FedCareX 2026, *Sensors* | 10.3390/s26196146 | Full |
| Feldwisch-Drentrup 2010, *Epilepsia* | 10.1111/j.1528-1167.2009.02497.x | Abstract |
| Gao 2024, *Comput Biol Med* | 10.1016/j.compbiomed.2024.109257 | Abstract |
| Gurbaxani 2026, Zenodo preprint | 10.5281/zenodo.25218964 | Full |
| HP-GNN 2026, *PLoS One* | 10.1371/journal.pone.0345470 | Full |
| Howsawi 2026, *Sensors* | 10.3390/s26227196 | Full |
| Ihle 2012, EPILEPSIAE | 10.1016/j.cmpb.2010.08.011 | Abstract |
| Jemal 2024, *Front Neuroinform* | 10.3389/fninf.2024.1303380 | Full |
| Kuhlmann 2018, *Brain* | 10.1093/brain/awy210 | Full |
| Meisel 2020, *Epilepsia* | 10.1111/epi.16719 | Abstract |
| Meng 2025 (3D-SERESNet), *iScience* | 10.1016/j.isci.2025.114171 | Full |
| Mohammad and Saeed 2025 (TUSZ counts), *MethodsX* | 10.1016/j.mex.2025.103574 | Full |
| Pal Attia 2023, *Epilepsia* | 10.1111/epi.17265 | Full |
| Shobana 2027 (PM-BGAQAN), *Dev Neurobiol* | 10.1002/dneu.70073 | Abstract |
| Sarvi Zargar 2023, *Cogn Neurodyn* | 10.1007/s11571-022-09809-y | Full |
| SeizeIT2 dataset v1.1.0 | 10.18112/openneuro.ds005873.v1.1.0 | Page |
| Shafiezadeh 2024, review, *J Neural Eng* | 10.1088/1741-2552/ad9682 | Full (accepted manuscript) |
| Shafiezadeh 2024, calibration, *Sensors* | 10.3390/s24092863 | Full |
| Shah 2018, TUSZ, *Front Neuroinform* | 10.3389/fninf.2018.00083 | Full |
| Siena dataset | 10.13026/5d4a-j060 | Page |
| Snyder 2008, *J Neural Eng* | 10.1088/1741-2560/5/4/004 | Full |
| Song 2026, review, *Artif Intell Med* | 10.1016/j.artmed.2026.103476 | Abstract |
| Stirling 2021, *Front Neurol* | 10.3389/fneur.2021.704060 | Full |
| Tian 2023, *Brain Sci* | 10.3390/brainsci13050820 | Abstract |
| Viana 2023, *Epilepsia* | 10.1111/epi.17252 | Abstract |
| West 2023, *J Neural Eng* | 10.1088/1741-2552/acae09 | Abstract |
| Winterhalder 2003, *Epilepsy Behav* | 10.1016/s1525-5050(03)00105-7 | Abstract |
| Yang 2026, *Biomed Signal Process Control* | 10.1016/j.bspc.2026.111792 | Abstract |
| Yin 2026, bioRxiv preprint | 10.64898/2026.03.11.711230 | Abstract |
| Zhang 2025, *Cogn Neurodyn* | 10.1007/s11571-024-10216-8 | Abstract |

## Search notes

I searched PubMed, OpenAlex and the web for combinations of: seizure prediction, forecasting, preictal, cross-patient, patient-independent, leave-one-patient-out, scalp EEG, SeizeIT2, Temple University Hospital, wearable and behind-the-ear. New papers appear monthly, so this is a strong sample and not a complete systematic review.
