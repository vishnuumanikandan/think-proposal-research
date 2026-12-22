# 04. Combining two warning signals, and how many false alarms people accept

Accessed 2026-12-22 for every source.

## Summary

1. **The Freiburg claim is correct, but it needs context.** Combining two EEG methods with AND raised mean sensitivity from about 25% to 43.2% at 0.15 false predictions per hour. It used 8 patients with *implanted* electrodes, and thresholds were chosen per patient on the same data that was scored. It does not show what happens on unseen patients.
2. **The draft formula FA ≈ R(1 − e^(−λW)) is only half of the rule.** It counts false alarms inside watch windows and leaves out the strict-threshold alarms outside them. The corrected formula is below. A simulation confirms it.
3. **The strict threshold decides the result.** With 2 false gate openings a day, the strict EEG setting must stay below about 0.65 false alarms a day (0.027 per hour) to keep the total under 1 a day.
4. **AUC > 0.80 is probably not enough for the combined target.** In a simple model, an EEG with AUC 0.80 gives about 50% combined sensitivity at 1 false alarm a day. Reaching 80% takes an AUC of about 0.93. EEG alone would need about 0.97, so the gate helps, but not enough by itself.
5. **"Under 1 false alarm per day" is looser than what users ask for.** Surveys point to about one false alarm per seizure, or 1–2 per week to 1–2 per month.

## How to read the source labels

| Label | Meaning |
|---|---|
| **[Full]** | I opened the full text |
| **[Abstract]** | I opened the abstract only |
| **[Page]** | I opened a company, news or regulator page |
| **[Index]** | Seen only in search-engine excerpts. Treat as **UNVERIFIED** |

*Detection* means noticing a seizure that has started. *Prediction* means warning before it starts. Prediction is much harder, so numbers from the two should not be compared directly.

## 1. The Freiburg AND/OR study

**Citation [Full].** Feldwisch-Drentrup H, Schelter B, Jachan M, Nawrath J, Timmer J, Schulze-Bonhage A. "Joining the benefits: Combining epileptic seizure prediction methods." *Epilepsia* 2010; 51(8):1598–1606. DOI [10.1111/j.1528-1167.2009.02497.x](https://doi.org/10.1111/j.1528-1167.2009.02497.x). The publisher site refused my request, so I read the [copy on the authors' university site](https://www.jeti.uni-freiburg.de/papers/j.1528-1167.2009.02497.x.pdf). I did not open the online supplement.

| Item | Detail |
|---|---|
| Patients | 8, drug-resistant focal epilepsy, under presurgical monitoring |
| Signal | Intracranial EEG (implanted electrodes), 1,456 hours, 153 seizures |
| Method 1 | Mean phase coherence: how synchronized two channels are |
| Method 2 | Dynamic similarity index: how much one channel differs from a reference period |
| AND rule | Both methods must alarm within a 30-minute combination window |
| OR rule | An alarm from either method counts |
| Settings | False prediction rate capped at 0.15/h; seizure expected within a 30-minute period |

| Rule | Mean sensitivity | Patients better than chance |
|---|---|---|
| Mean phase coherence alone | 24.8% | 2 of 8 |
| Similarity index alone | 24.2% | 2 of 8 |
| **AND** | **43.2%** | 4 of 8 |
| OR | 35.2% | 2 of 8 |

**The draft names the right rule.** 43.2% belongs to AND.

**What to know before citing it:**

- **AND did not raise sensitivity at fixed thresholds.** That is impossible, because AND can only remove alarms. The authors loosened both thresholds until the *combined* rule used up its 0.15/h allowance.
- **The thresholds were tuned on the scored data.** Channels were picked on the first part of each recording. The alarm threshold and the timing were then optimized on the same remaining data used to report sensitivity. The authors compare against a random predictor that is corrected for this tuning. A 2020 methods paper also lists the study as tuning thresholds on test data (Chen & Cherkassky 2020 [Full]).
- **It is patient-specific.** Nothing was tested on a patient the method had not seen.
- **On average, only AND beat the random predictor.** The single methods and OR did not.
- **Both signals were EEG.** The study does not test EEG plus a second kind of sensor.
- **Why AND worked here.** The authors conclude that the two methods' correct alarms overlapped more than their false alarms did. The scent + EEG idea needs the same property, and nobody has measured it.

**Where 0.15 per hour comes from.** It is the average seizure rate during presurgical monitoring, when medication is reduced: 3.6 per day. The same Freiburg group notes that ordinary drug-resistant patients average about 3 seizures a month (0.0042/h). At that rate, a method running at 0.15/h would produce at least 97% false alarms, even if it caught every seizure (Winterhalder 2003 [Full]).

**Suggested wording:** "In 8 patients with implanted electrodes, requiring two EEG prediction methods to agree raised mean sensitivity from about 25% to 43.2% at a fixed limit of 0.15 false predictions per hour, with thresholds tuned per patient (Feldwisch-Drentrup et al., 2010)."

## 2. Other studies that combined signals

**I found no study using a non-EEG signal to open a watch window for EEG prediction.** Research file 05 covers that search in more depth.

### Detection studies

| Study | Signals and patients | Fusion rule | Effect on false alarms |
|---|---|---|---|
| Vandecasteele 2021 [Full] | Behind-the-ear or temporal EEG + ECG; 135 patients, 896 seizures; patient-specific | OR | Sensitivity at an *equal* false alarm rate: 81% → 92%, 82% → 90%, and 84% → 84% in three databases. The combined rate was 1.90 per **hour** |
| Bhagubai 2023 [Full] | Behind-the-ear EEG + ECG; 42 patients | Algorithm (OR), then human reviewers saw EEG only or EEG + ECG | Reviewers: **6.5 → 2.4 per day (−63%)**; sensitivity 59.1% → 62.2% |
| Nielsen 2023 [Full] | Ear EEG, ECG, motion; 17 patients, results from **one** | Learned (support vector machine) | EEG alone 29/day, EEG + ECG 18/day (−38%), both at 91% sensitivity. All three signals: 21/day |
| van Andel 2017 [Full] | Heart rate + motion at night; 43 patients analyzed | Alarm on either signal | **Rose.** Motion 2.3, heart rate 4.3, both 5.9 per night; sensitivity 56%, 60%, 71% |
| Arends 2018 (NightWatch) [Full] | Heart rate + motion; 28 adults in residential care | Alarm on either signal | Median sensitivity 86%, 49% of alarms real. Heart rate drove the false alarms; motion caused none |
| Poh 2012 [Abstract] | Skin conductance + motion; 80 patients | Learned (support vector machine) | 0.74 per day, 94% sensitivity (15 of 16 seizures) |
| Onorati 2017 [Abstract] | Same signals; 69 patients | Learned, improved | 0.2 per day, 94.55% sensitivity |
| Fürbass 2017 [Abstract] | EEG, muscle and ECG signals; 92 patients | Combined algorithm | 12.8 per day (temporal), 22 per day (other); 86% sensitivity |
| Qaraqe 2016 [Abstract] | EEG + ECG | Decision fusion with an EEG override | 100% sensitivity, 99.91% specificity; no per-day rate in the abstract |
| Greene 2007 [Abstract] | EEG + ECG in newborns | Learned | Patient-specific 97.5% detected; unseen patients **81.4%** with about twice the false detections |

### Prediction studies

| Study | Signals and patients | Fusion rule | Result |
|---|---|---|---|
| Feldwisch-Drentrup 2010 [Full] | Two EEG methods; 8 | AND, OR | See section 1 |
| Schelter 2006 [Abstract] | EEG with separate sleep and wake references; 21 | Context switch | False predictions cut by **almost 50%** "without major changes in sensitivity" |
| Schelter 2011 [Abstract] | EEG adjusted for time of day; 8 | Context switch | Patients with significant prediction rose from 25% to 38% |
| Karoly 2017 [Abstract] | Implanted EEG + time of day; 9, about 320 days each | Combined probability model | Combined model did best; tested on 2,879 held-out days |
| Xiong 2021 [Abstract] | EEG + ECG; 16 | Combined forecaster | Mean AUC 0.68; the combined model was best in only 31% of patients |
| Zambrana-Vinaroz 2022 [Abstract] | Ear EEG + ECG + pulse | Learned | 85.4% sensitivity; no false alarm rate in the abstract |
| Hasija 2025 [Abstract] | Wearable signals without EEG | Learned fusion with time of day | Accuracy 74.4% → 81.7%, patient-agnostic |

**What this adds up to:**

- **OR raises sensitivity and adds false alarms.** In van Andel, 2.3 and 4.3 per night became 5.9, close to their sum.
- **AND or a second check cuts false alarms.** The clearest second-check result here is Bhagubai's 63%, but people did the checking.
- **The best precedent for the project's rule is context switching.** Schelter 2006 and Karoly 2017 changed how EEG was read based on a slower background signal. That is what a watch window does. Cite these alongside the Freiburg AND study.
- **Evidence on unseen patients is thin.** A 2026 review of 23 real-time EEG prediction studies found only three that tested on unseen patients, and none tested on a second dataset (Song 2026 [Abstract]).

## 3. The false-alarm formula, checked

### Symbols

| Symbol | Meaning |
|---|---|
| R_s | EEG false alarms per day at the sensitive threshold |
| R_t | EEG false alarms per day at the strict threshold (R_t ≤ R_s) |
| λ | False gate openings per day |
| W | Window length **in days** (90 minutes = 0.0625) |
| p | Share of time a window is open |
| q | Share of *EEG false alarms* that land in an open window |
| g | Chance a window is open when the EEG alarms before a real seizure |

### AND and OR basics

- **Independent detectors.** If each gives a false alarm in 15% of hours, AND gives 0.15 × 0.15 = 2.3% and OR gives 27.8%.
- **Correlated detectors.** If the two false alarms have a correlation of 0.3, AND gives 6.1%, almost three times as many. The general result is AND = a·b + ρ√(a(1−a)b(1−b)).
- **Sensitivity.** AND can never exceed the weaker detector at fixed thresholds. OR can never be below the stronger one.
- Fusion theory treats dependence the same way. The best rule for independent detectors has to be changed when their decisions are correlated (Kam 1992 [Abstract]).

### Derivation

1. A moment is covered if at least one gate opening happened in the previous W. For random (Poisson) openings, the chance of none is e^(−λW). So **p = 1 − e^(−λW)**. This assumes each new opening restarts the clock. It is a published result: Snyder et al. 2008 [Full] derive the same expression for a restarting warning light.
2. Inside windows, EEG false alarms arrive at R_s. Outside, they arrive at R_t.
3. Add the two parts:

> **FA = R_s(1 − e^(−λW)) + R_t·e^(−λW) = R_t + (R_s − R_t)·p**

**Verdict on the draft formula.** R(1 − e^(−λW)) is right only if (a) the EEG can never alarm outside a window, (b) windows restart, and (c) gate and EEG false alarms are independent. The project's rule breaks (a), because it keeps a strict threshold outside. The total can never fall below R_t.

**Use the general version when independence is unproven:**

> **FA = R_t + (R_s − R_t)·q**

Independence means q = p. The worst case is q = 1, where the gate removes nothing and FA = R_s.

### Adjustments

| Situation | Change |
|---|---|
| A new opening is ignored while a window is open | p = λW / (1 + λW), slightly smaller |
| Gate also rests for time D after each window | p = λW / (1 + λ(W + D)) |
| Odor lingers, so windows vary in length | p = 1 − e^(−λ × mean length); only the mean matters |
| Real pre-seizure openings also cover time | Replace λ with λ + (seizures per day × share with scent) |
| EEG ignores alarms for time D after one | About FA / (1 + FA·D); slightly too high because alarms cluster |
| A share κ of false gate openings also sets off an EEG false alarm | q = p + (κλ/R_s)(1 − p) |

**Units matter.** With λ = 2 per day and W = 1.5 *hours*, multiplying directly gives p = 95%. The correct value is 11.8%.

### Sensitivity

> **Se = S_t + g·(S_s − S_t)**

S_s and S_t are the EEG's sensitivities at the sensitive and strict thresholds. The formula assumes scent and EEG catch seizures independently. Because false openings sometimes cover a real seizure by luck, g = 1 − (1 − scent coverage)(1 − p).

### Simulation check

Script: `research/code/gated_false_alarms.py` (numpy, fixed seed, about 5 seconds, 100,000 simulated days per row). All rows use R_s = 3.6 per day (0.15/h) and W = 1.5 h.

| Quantity | Case | Formula | Simulated |
|---|---|---|---|
| Open share p | λ = 1 / 2 / 5 | 0.061 / 0.118 / 0.268 | 0.061 / 0.118 / 0.269 |
| Open share, non-restarting | λ = 1 / 2 / 5 | 0.059 / 0.111 / 0.238 | 0.059 / 0.111 / 0.238 |
| FA per day, R_t = 0 (draft formula) | λ = 1 / 2 / 5 | 0.218 / 0.423 / 0.966 | 0.215 / 0.426 / 0.971 |
| FA per day, R_t = 0.5 | λ = 1 / 2 / 5 | 0.688 / 0.864 / 1.332 | 0.687 / 0.863 / 1.333 |
| FA per day, R_t = 1.0 | λ = 1 / 2 / 5 | 1.158 / 1.306 / 1.698 | 1.162 / 1.303 / 1.698 |
| Open share, windows averaging 8.5 h | λ = 2 | 0.508 | 0.510 |
| FA with 1 h EEG rest (approximate) | λ = 2, R_t = 0.5 | 0.834 | 0.810 |

**Correlated case** (λ = 2, R_t = 0.5). Assuming independence predicts 0.864 per day.

| Source of correlation | Simulated FA per day | Corrected formula |
|---|---|---|
| Shared state (such as stress) for 15% of the time, tripling both rates | 0.94 | Use measured q = 0.140 |
| Same, ten times both rates | 1.25 | Use measured q = 0.244 |
| 10% of false gate openings also trigger the EEG | 1.01 | 1.016 |
| 25% | 1.25 | 1.244 |
| 50% | 1.62 | 1.624 |
| 100% | 2.39 | 2.384 |

**Even 10% shared triggers pushes this design past 1 per day.** That matters because Checkpoint 1 is expected to react to fear or stress, which may also disturb EEG through movement, sweat or arousal. No data exist to estimate q for scent and EEG.

### Worked examples for the project

**A. How strict must the outside threshold be?** Highest R_t that keeps the total under 1 per day:

| False gate openings per day | Time in windows | R_s = 3.6/day (0.15/h) | R_s = 2.4/day (0.10/h) | R_s = 1.2/day (0.05/h) |
|---|---|---|---|---|
| 1 | 6.1% | 0.83 | 0.91 | 0.99 |
| 2 | 11.8% | 0.65 | 0.81 | 0.97 |
| 5 | 26.8% | 0.05 | 0.49 | 0.93 |

At 5 false openings a day the strict EEG must be almost silent. For R_s = 3.6, the gate must stay under 2.8 false openings a day if R_t = 0.5, and under 5.2 a day even if R_t = 0.

**B. How good must the EEG be?** Strict-threshold sensitivity needed for 80% overall, if scent covers 78.7% of seizures:

| False gate openings per day | S_s = 80% | S_s = 85% | S_s = 90% | S_s = 95% |
|---|---|---|---|---|
| 1 | 80% | 60% | 40% | 20% |
| 2 | 80% | 58% | 37% | 15% |
| 5 | 80% | 53% | 26% | 0% |

Research file 01 gives 43% for S_s = 90%. That is the same calculation without lucky coverage from false windows.

**C. One combination that meets both targets on paper.** λ = 2 per day, R_s = 3.6 per day with 90% sensitivity, and R_t = 0.6 per day (0.025/h) with 40% sensitivity. This gives FA = 0.95 per day and Se = 80.6%. It needs 90% sensitivity at 0.15/h on unseen patients, which is far above the 43.2% Freiburg reached with implanted electrodes and tuned thresholds (over a shorter 30-minute prediction period).

**D. What AUC does that need?** This is an illustrative model with one EEG decision per hour and a bell-curve (equal-variance normal) ROC. Total FA is fixed at 1 per day.

| EEG AUC | EEG alone | Gated, λ = 1 | Gated, λ = 2 | Gated, λ = 5 |
|---|---|---|---|---|
| 0.80 | 29% | 50% | 50% | 48% |
| 0.85 | 40% | 61% | 60% | 57% |
| 0.90 | 53% | 72% | 72% | 68% |
| 0.95 | 72% | 86% | 86% | 81% |
| **AUC needed for 80%** | **0.97** | **0.93** | **0.93** | **0.95** |

- These rows keep R_s at 0.15/h. Letting R_s rise inside windows lowers the λ = 2 requirement to about 0.91.
- The exact values depend on the model. The direction does not: the gate helps, and AUC 0.80 with 0.15/h is too weak for the combined target.

**E. Scent alone is a competitor.** Alarming on every gate opening gives 78.7% sensitivity at λ false alarms a day. If λ is below 1, the EEG adds little. The EEG earns its place only when the gate opens falsely more often than users can accept. Phase 3 must report EEG alone, scent alone and the combined rule.

**F. The window can miss early scents.** The 68.2-minute warning is an average, and I found no published spread. If one trigger opens one 90-minute window, the spread decides how many seizures are covered (S_s = 90%, S_t = 40%, λ = 2):

| Spread of scent lead time | Combined sensitivity |
|---|---|
| None, or scent keeps the window open until the seizure | 81% |
| Standard deviation 34 min | 75% |
| Standard deviation 68 min | 66% |

The fix is to let continued scent restart the window.

**G. Mint could hold the gate open.** Breath menthone took about 418 minutes to clear after a peppermint capsule (research file 01). If skin behaved the same way, which is unknown, two exposures a day would keep the window open 51% of the time. With R_t = 0.5, false alarms would be about 2.1 a day.

### What to do in Phase 3

- Replace the draft formula with FA = R_t + (R_s − R_t)·q, and show results for q from p up to 1.
- Report R_t and S_t separately. They carry the result.
- Choose both thresholds on training patients only, then freeze them.
- Compare with a random predictor that spends the same time in warning (Snyder 2008).
- State that no paired scent + EEG data exist, so Phase 3 is a simulation and cannot demonstrate real performance.

## 4. What false-alarm rate do people accept?

| Study | Who | Finding | Device type |
|---|---|---|---|
| Van de Vel 2016 [Abstract] | 20 patients, 114 caregivers, 21 doctors | Most patients and caregivers want 100% detection and accept on average **one false alarm per seizure** (one per week if seizure-free). Doctors: 90% detection, and two per week to one per month | Detection |
| van Westrhenen 2022 [Full] | Parents; 55 answered this question | Top choices: 80% sensitivity with half of alarms real (29%), then 90% with a third real (24%). Parents prefer extra false alarms to missed seizures | Detection |
| Tovar Quiroga 2016 [Abstract] | 92 surveys | False positive and false negative rate should each be ≤ 25% | Detection |
| Hadady 2025 review [Full] | 34 studies | At least 90% sensitivity expected; acceptable rates from **1–2 per week to 1–2 per month** | Detection |
| Sivathamboo 2022 review [Abstract] | 22 studies, 3,299 people | Sensitivity ≥ 90% and low false alarm rates | Detection |
| Schulze-Bonhage 2010 [Abstract] | Outpatients in Freiburg and Coimbra | Sensitivity matters more than specificity; short prediction windows preferred. **Few would wear EEG electrodes long term** | **Prediction** |
| Janse 2019 [Abstract] | 493 respondents | Short forecast range most favored, implant least. Patients minded inaccuracy less than caregivers did | **Forecasting** |
| Grzeskowiak 2021 [Full] | 652 respondents | 65% would keep using a tool after a false warning; only 52% after a missed seizure | **Forecasting** |
| Miyajima 2018, conference abstract [Page] | 14 patients | 78.6% preferred a prediction window of 10 minutes or less; none accepted more than one hour | **Prediction** |

**How people behave with real alarms:**

- In 31 children's homes, caregivers attended 64% of true alarms overall. The typical (median) family attended 100% of true alarms but only 50% of false ones (Bosch 2025 [Abstract]).
- In 172 caregivers, false alarms were a main barrier but led fewer than 7% to stop (Grote 2026 [Abstract]).
- Among 242 users of wearable detectors, reported rates were 0 to 0.43 per day, and 84.6% kept using the device (Hadady 2023 [Abstract]).

**What this means for the "< 1 per day" target** (my calculations, at 80% sensitivity):

| Seizure frequency | Share of alarms that are real at 1 false alarm/day | False alarms/day under "one per seizure" |
|---|---|---|
| 1 per day | 44% | 1.0 |
| 1 per week | 10% | 0.14 |
| 3 per month | 7% | 0.10 |

- One a day matches the "one per seizure" standard only for someone with about daily seizures.
- I found no survey that asks people to accept a specific number of false *predictions* per day. A prediction alarm may cost more, since the user may stop driving or take medication, or less, since nobody needs rescuing. That is an open question.
- **Suggested wording:** "Under 1 false alarm per day is a first engineering milestone. User surveys of detection devices point to about one per seizure or one per week as the long-term goal."

## 5. False alarm rates of cleared devices

**All of these detect seizures. None predicts them.** Most cover only tonic-clonic (convulsive) seizures.

| Device | Signal | Sensitivity | False alarms | Status |
|---|---|---|---|---|
| Embrace (Empatica) | Wrist motion + skin conductance | 53 of 54 (98%) | 0.94/day overall; 0.67 in adults, 1.35 at ages 6–21 ([FDA K181861](https://www.accessdata.fda.gov/cdrh_docs/pdf18/K181861.pdf) [Full]) | FDA cleared. Embrace2 reportedly no longer sold [Index] |
| Embrace2 in a hospital unit | Same | 16 of 16 while worn; **0 of 510 focal seizures** | 0.077/day (Jahani 2026 [Abstract]) | As above |
| EpiMonitor (Empatica) | Same, on EmbracePlus | Low-sensitivity mode in home data: 80% adults, 87% ages 6–21 | 0.25/day adults, 0.34/day ages 6–21 ([FDA K250515](https://www.accessdata.fda.gov/cdrh_docs/pdf25/K250515.pdf) [Full]) | FDA cleared; on sale ([company](https://www.empatica.com/epimonitor/) [Page]) |
| NightWatch | Upper-arm heart rate + motion, sleep only | Median 100% in children (2023 trial); 86% in adults (2018) | Median 0.04/**hour**, about 0.3 per 8-hour night (van Westrhenen 2023 [Abstract]) | On sale in Europe ([company](https://nightwatchepilepsy.com) [Page]). US version for ages 4–16 cleared July 2025, listing 89% and 0.06/h ([510(k) mirror](https://fda.innolitics.com/device/K243199) [Page]) |
| Epi-Care (Danish Care) | Wrist motion | 90% | 0.2/day in hospital (Beniczky 2013), 0.1/day in the field (Meritam 2018) [Abstract] | [On sale](https://danishcare.co.uk) [Page]; CE marked [Index] |
| SPEAC (Brain Sentinel) | Upper-arm muscle signal | 76% overall; 100% (29 of 29) when placed correctly | 2.52/day overall; 1.44 when placed correctly (Halford 2017 [Abstract]) | FDA cleared. The "former manufacturer's" patents and technology were [bought by Novela Neurotechnologies in June 2022](https://www.einpresswire.com/article/574755275/novela-neurotechnologies-acquires-510-k-cleared-seizure-detection-assets-from-brain-sentinel) [Page]. A successor, miniSPEAC, was [announced in 2024](https://www.einpresswire.com/article/691263074/neureka-launches-minispeac-video-surface-electromyography-monitor-semg-improving-seizure-management-and-control) [Page] |
| EpiWatch (Apple Watch app) | Wrist | 46 of 47 (98%) | 0.08/day ([AAN release](https://www.aan.com/PressRoom/Home/PressRelease/5342) [Page]; trial Krauss 2026) | FDA cleared, by prescription ([company](https://epiwatch.com) [Page]) |

- **Overall range.** A 2023 review of high-level evidence gives 79.4–96% sensitivity and 0.20–1.92 false alarms per day (Meritam Larsen 2023 [Abstract]).
- **FDA's reported bar.** Empatica's paper states the requirement as a false alarm rate under 2 per day and a lower confidence bound on sensitivity above 0.7 (Onorati 2021 [Abstract]).
- **Comparison.** The project's "< 1 per day" is within the range of cleared detectors, but newer ones run at 0.1–0.35. EEG at 0.15/h alone is 3.6 per day, worse than every device in this table.

## Corrections needed in the draft

| Draft claim | Problem | Fix |
|---|---|---|
| "AND raised sensitivity ~25% → 43.2% at 0.15 FPR/h (Freiburg group, ~2010)" | Correct, but leaves out 8 patients, implanted EEG, per-patient tuning | Use the wording in section 1 |
| FA ≈ R(1 − e^(−λW)) per day | Omits strict-threshold alarms; assumes independence | FA = R_t + (R_s − R_t)·q, with q = 1 − e^(−λW) only if independent |
| EEG targets: AUC > 0.80 and < 0.15/h | Unlikely to deliver ≥ 80% combined sensitivity at < 1/day | Add a strict-threshold target, such as ≥ 40% sensitivity at ≤ 0.027/h, and call 80% a stretch goal |
| Combined rule < 1 false alarm per day | Reads as patient-acceptable | Call it a first milestone and cite the surveys |
| Combining signals "cuts false alarms" (if stated generally) | OR rules raise them | Say that AND rules and gating cut them, at a cost in sensitivity |

## UNVERIFIED items

- [ ] Embrace2 no longer on sale. Empatica's pages returned errors to me
- [ ] Epi-Care's CE mark, seen only in search excerpts
- [ ] Any numeric false-alarm tolerance in Schulze-Bonhage 2010. The full text is paywalled. It is the most relevant survey for this project, so get it through a library
- [ ] EpiWatch trial details beyond the press release; I did not open the paper
- [ ] FDA's own document for NightWatch+ US. FDA's site blocked me, so I used a third-party mirror
- [ ] How the Freiburg random predictor corrects for tuning (online supplement not opened)
- [ ] Valderrama et al. 2012, an EEG + ECG prediction study ([10.1016/j.bspc.2011.05.005](https://doi.org/10.1016/j.bspc.2011.05.005)). I found no results in any source I could open, so it is not in the table

**Not found anywhere:**

- [ ] Any paired scent + EEG recording, so q and the independence of scent and EEG sensitivity are unknown
- [ ] A false gate-opening rate for any menthone sensor. λ = 1, 2, 5 are assumptions. The nearest figure is about 2 a day, estimated from dog data in research file 01
- [ ] A survey of acceptable false *prediction* alarms per day

**Weakest parts of my own analysis:** the AUC table (one decision per hour and normal ROC curves are assumptions), and the correlated cases (the strengths are invented to show direction, not measured).

## Source list

All DOIs below were confirmed to resolve on 2026-12-22. FDA, company and news pages are linked where they appear.

| Source | DOI | Opened as |
|---|---|---|
| Arends J et al. 2018, *Neurology* 91:e2010 | [10.1212/WNL.0000000000006545](https://doi.org/10.1212/WNL.0000000000006545) | Full |
| Beniczky S et al. 2013, *Epilepsia* 54:e58 | [10.1111/epi.12120](https://doi.org/10.1111/epi.12120) | Abstract |
| Bhagubai M et al. 2023, *Bioengineering* 10:491 | [10.3390/bioengineering10040491](https://doi.org/10.3390/bioengineering10040491) | Full |
| Bosch AT et al. 2025, *Epilepsia* 66:3810 | [10.1111/epi.18534](https://doi.org/10.1111/epi.18534) | Abstract |
| Chen H-H, Cherkassky V 2020, *Neural Netw* 128:22 | [10.1016/j.neunet.2020.04.022](https://doi.org/10.1016/j.neunet.2020.04.022) | Full |
| Feldwisch-Drentrup H et al. 2010, *Epilepsia* 51:1598 | [10.1111/j.1528-1167.2009.02497.x](https://doi.org/10.1111/j.1528-1167.2009.02497.x) | Full (author site) |
| Fürbass F et al. 2017, *Clin Neurophysiol* 128:1466 | [10.1016/j.clinph.2017.05.013](https://doi.org/10.1016/j.clinph.2017.05.013) | Abstract |
| Greene BR et al. 2007, *Clin Neurophysiol* 118:1348 | [10.1016/j.clinph.2007.02.015](https://doi.org/10.1016/j.clinph.2007.02.015) | Abstract |
| Grote H et al. 2026, *Epilepsy Behav* 176:110914 | [10.1016/j.yebeh.2026.110914](https://doi.org/10.1016/j.yebeh.2026.110914) | Abstract |
| Grzeskowiak CL, Dumanis SB 2021, *Front Neurol* 12:717428 | [10.3389/fneur.2021.717428](https://doi.org/10.3389/fneur.2021.717428) | Full |
| Hadady L et al. 2023, *Epilepsia* 64 Suppl 4:S72 | [10.1111/epi.17189](https://doi.org/10.1111/epi.17189) | Abstract |
| Hadady L et al. 2025, *Epilepsia* 66 Suppl 3:4 | [10.1111/epi.18280](https://doi.org/10.1111/epi.18280) | Full |
| Halford JJ et al. 2017, *Epilepsia* 58:1861 | [10.1111/epi.13897](https://doi.org/10.1111/epi.13897) | Abstract |
| Hasija T et al. 2025, *Artif Intell Med* 169:103228 | [10.1016/j.artmed.2025.103228](https://doi.org/10.1016/j.artmed.2025.103228) | Abstract |
| Jahani A et al. 2026, *Epilepsia* 67:1802 | [10.1002/epi.70082](https://doi.org/10.1002/epi.70082) | Abstract |
| Janse SA et al. 2019, *Epilepsy Behav* 96:183 | [10.1016/j.yebeh.2019.04.018](https://doi.org/10.1016/j.yebeh.2019.04.018) | Abstract |
| Kam M et al. 1992, *IEEE Trans Aerosp Electron Syst* | [10.1109/7.256317](https://doi.org/10.1109/7.256317) | Abstract (OpenAlex) |
| Karoly PJ et al. 2017, *Brain* 140:2169 | [10.1093/brain/awx173](https://doi.org/10.1093/brain/awx173) | Abstract |
| Krauss et al. 2026, *Neurology Open Access* 2 | [10.1212/WN9.0000000000000111](https://doi.org/10.1212/WN9.0000000000000111) | Crossref record and press release only |
| Meritam P et al. 2018, *Epilepsia* 59 Suppl 1:48 | [10.1111/epi.14051](https://doi.org/10.1111/epi.14051) | Abstract |
| Meritam Larsen, Beniczky 2023, *Epilepsy Behav* 148:109486 | [10.1016/j.yebeh.2023.109486](https://doi.org/10.1016/j.yebeh.2023.109486) | Abstract |
| Miyajima M et al. 2018, American Epilepsy Society abstract 1.083 | [aesnet.org](https://aesnet.org/abstractslisting/views-of-patients-with-epilepsy-on-wearable-seizure-prediction-system-based-on-heart-rate-variability) | Page |
| Nielsen JM et al. 2023, *BMJ Neurol Open* 5:e000442 | [10.1136/bmjno-2023-000442](https://doi.org/10.1136/bmjno-2023-000442) | Full |
| Onorati F et al. 2017, *Epilepsia* 58:1870 | [10.1111/epi.13899](https://doi.org/10.1111/epi.13899) | Abstract |
| Onorati F et al. 2021, *Front Neurol* 12:724904 | [10.3389/fneur.2021.724904](https://doi.org/10.3389/fneur.2021.724904) | Abstract |
| Poh MZ et al. 2012, *Epilepsia* 53:e93 | [10.1111/j.1528-1167.2012.03444.x](https://doi.org/10.1111/j.1528-1167.2012.03444.x) | Abstract |
| Qaraqe M et al. 2016, *Epilepsy Behav* 58:48 | [10.1016/j.yebeh.2016.02.039](https://doi.org/10.1016/j.yebeh.2016.02.039) | Abstract |
| Schelter B et al. 2006, *Epilepsia* 47:2058 | [10.1111/j.1528-1167.2006.00848.x](https://doi.org/10.1111/j.1528-1167.2006.00848.x) | Abstract |
| Schelter B et al. 2011, *IEEE EMBC* 2011:1624 | [10.1109/IEMBS.2011.6090469](https://doi.org/10.1109/IEMBS.2011.6090469) | Abstract |
| Schulze-Bonhage A et al. 2010, *Epilepsy Behav* 18:388 | [10.1016/j.yebeh.2010.05.008](https://doi.org/10.1016/j.yebeh.2010.05.008) | Abstract |
| Sivathamboo S et al. 2022, *Neurology* 99:e1380 | [10.1212/WNL.0000000000200794](https://doi.org/10.1212/WNL.0000000000200794) | Abstract |
| Snyder DE et al. 2008, *J Neural Eng* 5:392 | [10.1088/1741-2560/5/4/004](https://doi.org/10.1088/1741-2560/5/4/004) | Full |
| Song Z et al. 2026, *Artif Intell Med* 180:103476 | [10.1016/j.artmed.2026.103476](https://doi.org/10.1016/j.artmed.2026.103476) | Abstract |
| Tovar Quiroga DF et al. 2016, *Seizure* 41:179 | [10.1016/j.seizure.2016.08.004](https://doi.org/10.1016/j.seizure.2016.08.004) | Abstract |
| van Andel J et al. 2017, *Epilepsia Open* 2:424 | [10.1002/epi4.12076](https://doi.org/10.1002/epi4.12076) | Full |
| Van de Vel A et al. 2016, *Epilepsy Behav* 62:121 | [10.1016/j.yebeh.2016.06.029](https://doi.org/10.1016/j.yebeh.2016.06.029) | Abstract |
| Vandecasteele K et al. 2021, *Epilepsia* 62:2333 | [10.1111/epi.16990](https://doi.org/10.1111/epi.16990) | Full |
| van Westrhenen A et al. 2022, *Epilepsia* 63:1152 | [10.1111/epi.17202](https://doi.org/10.1111/epi.17202) | Full |
| van Westrhenen A et al. 2023, *Epilepsia* 64:2137 | [10.1111/epi.17654](https://doi.org/10.1111/epi.17654) | Abstract |
| Winterhalder M et al. 2003, *Epilepsy Behav* 4:318 | [10.1016/S1525-5050(03)00105-7](https://doi.org/10.1016/S1525-5050(03)00105-7) | Full ([author site](https://jeti.uni-freiburg.de/papers/winterhalder_printed.pdf)) |
| Xiong W et al. 2021, *Int J Neural Syst* 31:2150039 | [10.1142/S0129065721500398](https://doi.org/10.1142/S0129065721500398) | Abstract |
| Zambrana-Vinaroz D et al. 2022, *Sensors* 22:9372 | [10.3390/s22239372](https://doi.org/10.3390/s22239372) | Abstract |

## Search notes

I searched PubMed, Europe PMC full text, OpenAlex, Crossref, FDA's 510(k) documents and the open web. "Full" for long papers means I opened the whole text and searched it for the methods and results used here; I read the Freiburg 2010 paper from introduction to discussion.
