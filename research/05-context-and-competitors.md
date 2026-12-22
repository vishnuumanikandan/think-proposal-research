# 05. Background statistics, competitors and THINK rules

Accessed 2026-12-22 for every source.

## Summary

1. **There are two direct competitors, and one already uses two signals.** Know Biological/Sandia (VoLI) and AMG Detection (Joey) are both building wearables that sense seizure odors, menthone included. AMG's site describes a chemical early signal followed by vital-sign sensors that "confirm the event".
2. **I found no one who opens an EEG alarm window with a chemical signal, or who measures how that changes false alarms.** The proposal can still claim that part. It cannot claim to be first to sense menthone, or first to pair an odor signal with a second signal.
3. **Most background statistics hold up, but three need new wording:** the injury figure, the service-dog cost, and the drug-resistance share.
4. **The evidence that dogs reliably predict seizures is weak.** A 2024 randomized trial found seizure dogs reduce seizure frequency, but its authors say alerting "cannot be trained".
5. **THINK:** due January 1, 2027. Ten pages, double spaced, 12-point Times New Roman or Arial, budget up to $1,000. The guidelines say nothing about AI use or human subjects. The PDF linked from the site is still labeled 2025-2026.

## How to read the source labels

| Label | Meaning |
|---|---|
| **[Full]** | I opened the full text |
| **[Abstract]** | I opened the PubMed abstract only |
| **[Page]** | I opened a web page, patent, registry or official record |
| **[Index]** | I saw it only in search-engine excerpts. Treat as **UNVERIFIED** |

## Verified statistics

| Claim | Exact figure and wording | Source | Link |
|---|---|---|---|
| People with epilepsy worldwide | "Around 50 million people worldwide have epilepsy" | WHO fact sheet, dated 7 Feb 2024 [Page] | [WHO](https://www.who.int/news-room/fact-sheets/detail/epilepsy) |
| Premature death | "The risk of premature death in people with epilepsy is **up to three times higher** than for the general population" | WHO, same page [Page] | [WHO](https://www.who.int/news-room/fact-sheets/detail/epilepsy) |
| US adults | "about **2.9 million** U.S. adults 18 and older reported having active epilepsy" in 2021 and 2022; "about 1% of all U.S. adults" | CDC, dated 15 May 2024 [Page] | [CDC](https://www.cdc.gov/epilepsy/data-research/facts-stats/index.html) |
| US children | "About **456,000** U.S. children 17 and younger have active epilepsy" | CDC, same page [Page] | [CDC](https://www.cdc.gov/epilepsy/data-research/facts-stats/index.html) |
| US adults still having seizures | About 1.5 million: 36.2% of adults with active epilepsy had seizures despite medication, and 14.7% had seizures and took none | Kobau 2024 [Abstract] | [10.1016/j.yebeh.2024.109852](https://doi.org/10.1016/j.yebeh.2024.109852) |
| Drug resistance (draft's source) | "about a third of patients with epilepsy still suffer from drug resistance" (abstract); "prevalence of DRE is 30% (95% CI: 19–42%)" (body) | Guery & Rheims 2021 [Full] | [10.2147/NDT.S256699](https://doi.org/10.2147/NDT.S256699) |
| Drug resistance (where measured) | **13.7%** (9.2–19.0) in the general community; **36.3%** (30.4–42.4) in clinic patients | Sultana 2021, 103 studies [Abstract] | [10.1212/WNL.0000000000011839](https://doi.org/10.1212/WNL.0000000000011839) |
| SUDEP, adults | "1.2/1,000 patient-years (95% CI 0.64-2.32) (**low confidence** in evidence)"; "typically affects 1 in 1,000 adults with epilepsy per year" | AAN/AES guideline, Harden 2017 [Abstract] | [10.1212/WNL.0000000000003685](https://doi.org/10.1212/WNL.0000000000003685) |
| SUDEP, children | "0.22/1,000 patient-years (95% CI 0.16-0.31)". The *Neurology* abstract rates this "moderate confidence"; the *Epilepsy Currents* reprint says "high confidence", so do not quote a confidence level; "in 1 year, SUDEP typically affects 1 in 4,500 children" | Same | Same |
| Injury | "**Ten percent** of patients experienced an injury in the preceding year" (819 patients) | Tan 2019, Tasmanian Epilepsy Register [Abstract] | [10.1111/epi.14659](https://doi.org/10.1111/epi.14659) |

## Corrections needed in the draft

| Draft claim | Problem | Safer wording |
|---|---|---|
| "Seizures injure ~1 in 10 people with epilepsy per year" | The abstract reports injuries in people with epilepsy, not injuries proven to be caused by seizures. The data are self-reported, from 2001–2002 | "In a community register of 819 Australians with epilepsy, 10% reported an injury in the past year, and recent seizures were strongly linked to injury (Tan et al., 2019)" |
| "~1/3 drug-resistant" | Fine as a common summary, but community studies give about 14% and clinic studies about 36% | "About a third of patients seen in clinics have seizures that drugs do not control (Guery & Rheims, 2021; Sultana et al., 2021)" |
| "Service dogs cost $15,000–$40,000; ~2-year waits" | Mixes the client's fee with the cost to train. Real fees run from $0 to $26,000, training costs from about $30,000 to $73,000, and waits from 6 months to several years | "Seizure-dog groups report spending about $30,000–$73,000 per dog. Clients pay $0 to about $26,000 and can wait from 6 months to several years" |
| Any "first" or "only" claim about sensing menthone, or about odor plus a second signal | Not true; see section 4 | "I found no published system that uses an odor signal to open an EEG alarm window" |

The WHO wording in the draft (50 million, up to 3x, 2024) is correct.

## 1. Background statistics

- **Adding the CDC figures gives about 3.4 million Americans** (my sum). They come from two surveys with different questions, so call it approximate.
- **Mortality varies.** A review of high-income countries found raised premature death in every population study. The risk was especially high in people under 50 and in those whose seizures continue (Thurman 2017 [Abstract]).
- **Drug resistance depends on who is counted.** A 2026 pooled estimate for low- and middle-income countries was 13.3% (Bahadori 2026 [Abstract]). In a 30-year Glasgow clinic cohort, 63.7% were seizure-free at the end, so more than a third were not (Chen 2018 [Abstract]).
- **SUDEP's main risk factor is generalized tonic-clonic seizures** (Harden 2017 [Abstract]). The adult interval of 0.64 to 2.32 per 1,000 equals roughly 1 in 1,560 to 1 in 430 (my arithmetic).

**A result that weakens the motivation.** In Tan 2019, having a warning before seizures first looked protective against injury (odds ratio 0.39). After adjusting for seizure frequency, the effect "was entirely explained by seizure frequency" and was no longer significant. Those were natural warnings, not device alerts, so this does not show that a device would fail. It does mean the proposal should say a warning *could* let someone get safe, not that warnings are proven to prevent injury.

## 2. Seizure dogs

### Alert versus response

- A **response** dog is trained to act during or after a seizure: fetch a phone, get help, lie next to the person.
- An **alert** dog warns before a seizure. Groups disagree on whether this can be trained.
  - Paws With A Cause: its dogs "are NOT trained to predict seizures. While some may naturally develop alerting abilities over time, this behavior is neither guaranteed nor consistent" [Page].
  - Little Angels and Medical Mutts advertise scent-based alert training [Page].

### Costs and waits, from the organizations' own pages

| Organization | Type offered | Cost to the organization | Client pays | Wait |
|---|---|---|---|---|
| [Canine Assistants](https://www.canineassistants.org/faqs-about-canine-assistants/) (GA) | Response | "well over $32,000" lifelong care | $0 | "it can be several years"; about 300 waiting |
| [4 Paws for Ability](https://www.4pawsforability.org/faq/) (OH) | "Scent & behavioral seizure response" | $40,000–$43,000 | $20,000, or $23,000 for some breeds, plus $50 application | About 2 years *after* the fee is raised |
| [Little Angels](https://littleangelsservicedogs.org/fully-trained-dogs/) (CA) | Alert and response | $63,000 average | $21,500 plus $75 application | About 100 waiting; 22–23 dogs placed a year |
| [Assistance Dogs of the West](https://adw505.org/faq/) (NM) | Response, New Mexico only | About $73,000 | $17,500 | 1–3 years |
| [Medical Mutts](https://www.medicalmutts.org/our-service-dogs/seizure-alert-dogs) (IN) | Alert | "$30,000+" | $16,000–$26,000 | 6–24 months |
| [Paws With A Cause](https://pawswithacause.org/epileptic-seizure-response-dogs/) (MI) | Response | Not on the page I opened | Not on the page I opened | Not on the page I opened |

All rows are [Page].

- Little Angels' queue works out to more than 4 years (100 ÷ 22.5). Canine Assistants' works out to nearly 4 (300 ÷ about 78 a year, from six camps of 12–14). These are my estimates and cover all dog types, not only seizure dogs.
- Several groups require at least one seizure a month, so many patients would not qualify.

### How many US organizations

There is no official count. My best estimate is **about 20 accredited groups, and at least 34 when non-accredited trainers are included.**

| Source | Count | Caution |
|---|---|---|
| [Assistance Dogs International, North America directory](https://assistancedogsinternational.org/member-search/?query=%28Region.eq.ADINA%29) [Page] | 21 of 118 members list "Seizures"; 20 are in the US | Self-reported; does not separate alert from response |
| [ServiceCanines.org](https://servicecanines.org/providers/) [Page] | 20 of 192 US programs list "Seizure" | Unofficial directory; some only coach owners |
| Both combined, duplicates removed | 34 | My count, by name matching |
| Dalziel 2003 [Abstract] | 15 trainers identified | Over 20 years old |

### How reliable alert dogs are

| Study | Finding |
|---|---|
| Catala 2018 review [Full] | Only 5 of 28 studies qualified, 4 of them owner questionnaires. Owners reported 70–85% accuracy and alerts from 10 seconds to 5 hours ahead. Rigor was "generally poor" |
| Ortiz & Liporace 2005 [Abstract] | Two dogs checked against video-EEG. Alerting was "poor for patient 1 and misleading for patient 2" |
| Brown & Goldstein 2011 [Abstract] | "no rigorous data exist as to whether seizure prediction by SADs is better than chance" |
| EPISODE trial, van Hezik-Wester 2024 [Full] | Randomized, 25 adults with severe epilepsy. Seizure frequency fell 3.1% per 28-day period with a dog, or 33.9% over a year. The authors state that "alerting behavior cannot be trained" |
| EPISODE interviews, 2026 [Abstract] | Patients reported "unmet expectations, particularly regarding alerting behaviour" |
| Luff 2024 review [Abstract] | "a lack of well-controlled, prospective studies" |

**For the proposal:** dogs have trial evidence of helping people live with epilepsy, and little objective evidence of predicting seizures. Do not present alert dogs as a proven warning system.

## 3. Know Biological, Sandia and newer chemical sensors

### The patents

US 11,559,246 **is** a Know Biological/Sandia patent. All five below list the same three inventors (Arnold, Moorman, Whiting) and both owners. I read all five: three on Google Patents, two as USPTO PDFs that I converted to text.

| Patent | Granted | What it claims | Names menthone in the claims? |
|---|---|---|---|
| [US 11,020,042](https://patents.google.com/patent/US11020042B2/en) | Jun 2021 | Adhesive skin patch, gas chromatography column and ionizing detector | **Yes**, claim 1 |
| [US 11,272,875](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11272875) | Mar 2022 | Heated skin collector | **Yes**, claim 2 |
| [US 11,559,246](https://patents.google.com/patent/US11559246B2/en) | Jan 2023 | Wristband that collects, separates and identifies skin volatiles | No; the description names it |
| [US 11,642,074](https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/11642074) | May 2023 | Method of detecting a seizure with a patch | **Yes**, claim 16 |
| [US 11,744,509](https://patents.google.com/patent/US11744509B2/en) | Sep 2023 | Heated collector with flow channel and sweat barrier | **Yes**, claim 12 |

**Target compounds:** "at least one of menthone, menthyl acetate, and 3-ethoxy-3,7-dimethyl-1,6-octadiene" (11,020,042, claim 1).

These patents rely on gas chromatography or a heated collector. A MIP coating on a QCM is a different sensing method. This is a reading of the text, not legal advice.

### VoLI's status in 2026

- **On the company's site now [Page]:** market date "2027", pre-orders opening "soon", FDA Breakthrough Device designation granted, and "still in review for FDA market approval" ([FAQ](https://www.knowmonitors.com/faqs)).
- **Breakthrough designation** was reported on 13 May 2025, with "full-scale clinical trials" to start in Q3 2025 ([MedPath news](https://trial.medpath.com/news/know-biological-s-voli-seizure-monitor-receives-fda-breakthrough-device-designation) [Page]). The designation speeds review. It is not approval.
- **I found no sign of the trial.** ClinicalTrials.gov lists no study sponsored by Know Biological. The openFDA 510(k) database has no clearance under that name. I found no peer-reviewed performance data.

### Newer chemical seizure sensors

| Project | Sensor | Status |
|---|---|---|
| **AMG Detection, "Joey"** (University of Georgia spinout) | Carbon-nanotube transistor array for nine compounds, menthone included | Pre-clinical. [NSF award 2604491](https://api.nsf.gov/services/v1/awards.json?id=2604491), $305,000, July 2026 to June 2027 [Page] |
| **Hu 2025** (Chinese Academy of Sciences) | Electrochemical menthone electrode | Lab only. Detection limit 0.3 mM, tested in buffer solution [Abstract] |
| **EPIC pilot** (Netherlands) | Electronic nose on breath and body odor | 10 enrolled, recruitment stopped, no results found ([registry](https://onderzoekmetmensen.nl/en/trial/55086) [Page]) |

## 4. Competitor check: chemical signal plus a second signal

**Has anyone combined them? Yes, in patents, a funded startup and a concept paper. I found no published human results from any of them.**

| Who | Chemical signal | Second signal | How they combine | Evidence so far |
|---|---|---|---|---|
| **AMG Detection** [Page] | Skin volatiles | Heart rate, SpO₂ "& more" | Early chemical signal, then vital signs "confirm the event and determine the seizure type" | Pre-clinical; "preparing for first-in-human validation" |
| **AMG's NSF project** [Page] | Nine volatiles | **EEG** | "collecting synchronized VOC and EEG data in an epilepsy monitoring unit to train and refine predictive algorithms" | Under way until June 2027 |
| **US 2025/0009285** (Univ. of Georgia) [Page] | Nine volatiles | Heart rate, temperature, skin impedance, movement | Vital sign "correlated to epileptic seizure type" | Published application, not confirmed as granted |
| **US 11,559,246** (Know Biological/Sandia) [Page] | Skin volatiles | Temperature, heart rate, blood pressure, blood oxygen | Optional sensors on the same wristband | Granted patent |
| **Vedu 2026 review** [Full] | Electronic nose | **EEG** and heart-rate variability | Proposed sensor layer for Alzheimer's patients who have seizures | Concept only; no device or data |

### What the patents say

**US 11,559,246, claim 9:** "further comprising a biomarker sensor configured to detect a biomarker of the user."

**Its description:** "The additional biomarkers can be monitored for detection of seizures and/or other health conditions, or can simply be monitored for informational purposes. … a temperature sensor 330 a for detecting temperature, a heart rate sensor 330 b …, a blood pressure sensor 330 c …, and a blood oxygen sensor 330 d". It also allows "additional biomarker sensors 330 for detecting various other biomarkers", which is open-ended.

**US 2025/0009285** (filed June 2024, inventor Ashley Galanti):

- Claim 10 lists the volatiles as "menthone, L-menthyl acetate, valencene, β-cubebene, (-)-β-bourbene, 4-tert-butylcyclohexyl acetate, camphor, pentadecanal, ethyl linalyl ether, or any combination thereof".
- Claim 18: "collecting at least one vital sign from the subject, wherein the at least one vital sign is correlated to epileptic seizure type".
- Claim 19: "heart rate, body temperature, skin impedance, body movements, or any combination thereof".

- Claim 17 predicts a seizure "from about 10 minutes to about 45 minutes prior". That overlaps the project's 90-minute window.

**None of these six patent documents mentions EEG as part of the device.** I searched the text of each. The only EEG hits in the Know Biological/Sandia family were titles in the cited-patents lists. Three of the documents were scans converted to text, so a missed word is possible.

A two-stage alarm without chemistry also exists. US 12,611,136 (Imam Abdulrahman Bin Faisal University) raises a warning from skin conductance, then checks breathing rate to confirm the seizure. I read its abstract only [Page].

### What this means for the proposal

| Do not claim | Can claim, as "I found no…" |
|---|---|
| First menthone or seizure-odor sensor | A MIP-QCM sensor aimed at menthone (topic 02 checks this) |
| First to pair odor with another signal | An odor signal that changes the EEG alarm threshold for a set window |
| First two-stage "early signal, then confirm" design | Measured false alarms per day and sensitivity of such a rule, against EEG alone, on unseen patients |

- **Name AMG and VoLI in the "Current Work" section.** THINK asks for the state of the art, and a judge can find both in one search.
- **AMG is the bigger threat to novelty.** It has federal funding, the same compound list, and plans to record odor and EEG together.
- **AMG's numbers are not evidence.** Its site advertises "<5%" false positives and a 45-minute window while also saying human testing has not started. An NSF award is not proof that the odor signal is real.
- **All these groups trace back to the same work.** The AMG application cites Davis 2017 and Maa 2021a, and its founder interned at Canine Assistants ([YOUR R&D interview](https://yourrnd.com/blog/seizure-prediction-technology-meet-amg-detection/) [Page]). More companies does not mean more independent evidence for menthone.
- **The project's strongest open ground is Phase 3.** An open, honest test of whether gating helps would be useful whichever chemical sensor wins.

### Search log

All searches ran on 2026-12-22.

| Database | Query | Hits | Relevant |
|---|---|---|---|
| PubMed | `menthone AND (seizure OR epilepsy OR epileptic)` | 4 | Hu 2025, Maa 2021b; two are drug studies |
| PubMed | `(seizure OR epilep*) AND ("volatile organic" OR odor OR odour OR scent OR "electronic nose" OR menthone) AND (EEG OR electroencephal*) AND (predict* OR forecast* OR warning OR alert*)` | 7 | Maa 2021a, Catala 2020; neither combines signals |
| PubMed | `(menthone OR "volatile organic compounds" OR "electronic nose" OR odor OR odour OR scent) AND (seizure OR epilepsy) AND (sensor OR wearable OR device) AND (EEG OR electrocardiogra* OR "heart rate" OR accelerom* OR multimodal)` | 8 | None |
| PubMed | `(seizure OR epilepsy) AND ("volatile organic compounds" OR "electronic nose") AND 2024:2026[dp]` | 6 | Bearden 2026, Luff 2024 |
| Europe PMC | Title/abstract: seizure terms + odor terms + EEG, heart rate, ECG or multimodal, 2015–2026 | 10 | None combine signals |
| Europe PMC | `menthone AND (seizure OR epilepsy) AND (wearable OR sensor) AND EEG` | 3 | None |
| Europe PMC preprints | Seizure terms + volatile, electronic nose, menthone, odor or sweat | 8 | None combine signals |
| OpenAlex | Seizure + odor + EEG + prediction + sensor, 2018 onward | 407; read top 50 | Catala 2020, van Dartel 2020 |
| NSF Awards | `"seizure" "volatile organic"` | 1 | AMG Detection |
| NIH RePORTER | `seizure volatile organic compounds odor` | 0 | None |
| ClinicalTrials.gov | Sponsor: Know Biological; AMG Detection | 0; 0 | None |
| ClinicalTrials.gov | Seizure terms + volatile, odor, electronic nose, sweat, scent or canine | read first 50 | NCT05865561 (see topic 01) |
| Web search | 12 queries, listed below | no count given | AMG, VoLI, Vedu 2026 |
| Web search, patent sites only | 2 queries, listed below | no count given | Know Biological/Sandia family |

**Web queries, main terms only:**

- Odor plus a second signal: seizure prediction, volatile compounds, sweat sensor and EEG; electronic nose, sweat odor and EEG; electronic nose or volatile compounds, wearable, 2026 results
- Startups and student projects: seizure sweat-odor startups 2025–2026; scent sensor plus EEG headband, two-stage alert, science fair
- Companies: Know Biological status 2026; VoLI 2026; AMG Detection; AMG "Joey"
- Patents: volatile compounds plus EEG; University of Georgia nanotube seizure sensor; US 2025/0009285
- Patent sites only: volatile compounds plus EEG, heart rate and motion; the same with electronic nose, 2022–2025, Chinese, Korean and international filings

**Limits of this search:** I did not search Espacenet or Chinese and Korean patent databases. Google Patents blocked automated access partway through, so patent coverage is thinner than paper coverage.

## 5. MIT THINK guidelines

### Which document applies

- The [THINK site](https://think.mit.edu/) shows the 2026–27 dates [Page]. Its "full guidelines" link opens a [PDF](https://think.mit.edu/static_files/THINK_Program_Guidelines_2026.pdf) titled **"2025-2026: Complete Guidelines"**, with last year's dates inside [Full].
- I found no 2026–27 PDF. Treat the format rules below as current because the site links to them, and recheck the site before submitting.

### Rules that can disqualify

"Please read these guidelines carefully and adhere strictly to the format provided… **Failure to follow this format may result in disqualification.**"

| Item | Exact rule |
|---|---|
| Deadline | "Applications for THINK 2026–27 are due January 1, 2027." Last year's PDF set the time at 11:59pm EST; the 2027 time is not stated |
| Font | "12-point Times New Roman or Arial font" |
| Spacing | "Double spaced (1.5 not allowed) with 1 inch margins" |
| Length | "Page limit: 10 pages. (References will not count against the 10 page limit.)" |
| Abstract | "up to 250 words", covering motivation, goals and approach |
| Figures | "Include any tables and figures in the body of the text." |
| Citations | "Cite all consulted sources using the APA format", in the text and in a reference list. Images that are not your own must be cited |
| Budget | "total costs do not exceed the program budget of $1000 per project"; table with item, amount, cost and supplier links |
| File | One PDF, uploaded through a Google Form that also asks short-answer questions |

**The two sources conflict on figures.** The website FAQ says extra pages "can only contain references, cover pages, and figures". The PDF says they "can only contain references". Keep everything except references inside 10 pages.

### Eligibility

- "full-time high school students (i.e. attending a public, private, or home school) at the time of application"
- "permanent U.S. residency during the academic year"; citizenship is not required
- One proposal per academic year, by one student or a pair

### Required sections

"Make sure to address **every bullet point** in this outline."

1. **Project title:** name, school, optional mentor
2. **Abstract**
3. **Idea:** problem, current work, solution
4. **Plan:** approach, resources, goals, risks, timeline, current progress and need for funding, budget
5. **References**

Easy to miss:

- **Risks:** "Identify **at least three** issues you might encounter" and a strategy for each.
- **Goals:** milestones, completion criteria and performance specifications.
- **Timeline:** how progress will be documented between milestones.
- **Benefit:** "Proposals which do not explain what the applicant(s) will gain from the program **will not be selected**."

### Judging criteria

A panel of MIT undergraduates scores five things:

| Criterion | What they ask | Where this project is exposed |
|---|---|---|
| Impact | "How relevant, important, or interesting is the identified problem?" | Low risk |
| Innovation | "How novel or creative is the proposed solution?" and how it improves on existing ones | AMG and VoLI must be addressed directly |
| Clarity | Clear goals and timeline; can results be "clearly and reliably evaluated"? | Four phases is a lot to explain in 10 pages |
| Feasibility | Within cost, resources and "the one semester time frame" | Phase 4 depends on lab access |
| Benefit | How much the project gains from THINK funding and mentorship | Phases 1–3 need only a laptop, so say what mentors and money add |

### Timeline and odds

| Date | Event |
|---|---|
| January 1, 2027 | Applications due |
| January 30, 2027 | Semifinalists announced and interviewed |
| February 2027 | Finalists announced; trip to MIT |
| June 2027 | Projects completed and presented |

- Finalists have roughly four months of project time.
- Last cycle had 1,042 applications, 29 semifinalists and 5 finalists ([2025–26 results](https://think.mit.edu/static_files/Results_2026.pdf) [Full]). That is about 2.8% and 0.5% (my arithmetic).

### AI use and human subjects

- **AI use: no rule found.** I searched the guidelines, the site and its FAQ, and THINK's [resources document](https://think.mit.edu/static_files/THINK_Program_Resources.pdf). None mentions ChatGPT, generative AI or AI-written text. The closest line is "do NOT plagiarize, always make sure to cite your sources".
- **Human subjects: no rule found.** The same documents never mention human subjects, ethics review or safety approval.
- **No rule does not mean permission.** The application form needs a Google sign-in, so I could not read its questions, which may cover either topic. Open the form early, and email think@mit.edu if it is unclear.
- **My suggestion:** state in one sentence how AI tools were used, and state that the project uses public, de-identified EEG and tests no one.

## UNVERIFIED items

**THINK**
- [ ] The application form's questions, including any on AI or human subjects (sign-in required)
- [ ] The exact closing time on January 1, 2027
- [ ] Whether updated 2026–27 guidelines will replace the current PDF

**Competitors**
- [ ] Whether Know Biological's trial began. A missing registry entry does not prove it did not
- [ ] Current legal status of US 2025/0009285 (granted, pending or abandoned)
- [ ] Whether AMG's product uses EEG at all. The NSF abstract mentions EEG only for data collection
- [ ] AMG's claims of <5% false positives and "up to 95% accuracy", and VoLI's claim of up to 40 minutes' warning. All are company statements with no published data found
- [ ] Relevant patents outside the US, or filed too recently to be published

**Seizure dogs**
- [ ] Can Do Canines and the Epilepsy Foundation's seizure-dog pages (both refused automated access)
- [ ] Paws With A Cause's fee and wait
- [ ] A true national count of seizure-dog organizations

**Statistics**
- [ ] Whether Tan 2019 separated seizure-caused injuries from others (needs the full text)
- [ ] Harden 2017 beyond its abstract

## Source list

Web pages and patents are linked where they appear above.

| Source | DOI | Opened as |
|---|---|---|
| Bahadori AR et al. 2026, *Epilepsy Behav* 183:111135 | [10.1016/j.yebeh.2026.111135](https://doi.org/10.1016/j.yebeh.2026.111135) | Abstract |
| Bearden DJ et al. 2026, *Epilepsy Res* 228:107948 (authors include AMG's founder) | [10.1016/j.eplepsyres.2026.107948](https://doi.org/10.1016/j.eplepsyres.2026.107948) | Abstract |
| Brown SW, Goldstein LH 2011, *Epilepsy Res* 97:236 | [10.1016/j.eplepsyres.2011.10.019](https://doi.org/10.1016/j.eplepsyres.2011.10.019) | Abstract |
| Catala A et al. 2018, *PLoS One* 13:e0208280 | [10.1371/journal.pone.0208280](https://doi.org/10.1371/journal.pone.0208280) | Full |
| Chen Z et al. 2018, *JAMA Neurol* 75:279 | [10.1001/jamaneurol.2017.3949](https://doi.org/10.1001/jamaneurol.2017.3949) | Abstract |
| Dalziel DJ et al. 2003, *Seizure* 12:115 | [10.1016/s105913110200225x](https://doi.org/10.1016/s105913110200225x) | Abstract |
| Guery D, Rheims S 2021, *Neuropsychiatr Dis Treat* 17:2229 | [10.2147/NDT.S256699](https://doi.org/10.2147/NDT.S256699) | Full |
| Harden C et al. 2017, *Neurology* 88:1674 (also *Epilepsy Curr* 17:180, [10.5698/1535-7511.17.3.180](https://doi.org/10.5698/1535-7511.17.3.180)) | [10.1212/WNL.0000000000003685](https://doi.org/10.1212/WNL.0000000000003685) | Abstract |
| Hu Z et al. 2025, *Adv Healthc Mater* 14:e2500764 | [10.1002/adhm.202500764](https://doi.org/10.1002/adhm.202500764) | Abstract |
| Kobau R et al. 2024, *Epilepsy Behav* 157:109852 | [10.1016/j.yebeh.2024.109852](https://doi.org/10.1016/j.yebeh.2024.109852) | Abstract |
| Luff GC et al. 2024, *Epilepsy Behav* 150:109563 | [10.1016/j.yebeh.2023.109563](https://doi.org/10.1016/j.yebeh.2023.109563) | Abstract (full text read for topic 01) |
| Ortiz R, Liporace J 2005, *Epilepsy Behav* 6:620 | [10.1016/j.yebeh.2005.02.012](https://doi.org/10.1016/j.yebeh.2005.02.012) | Abstract |
| Sultana B et al. 2021, *Neurology* 96:805 | [10.1212/WNL.0000000000011839](https://doi.org/10.1212/WNL.0000000000011839) | Abstract |
| Tan M et al. 2019, *Epilepsia* 60:518 | [10.1111/epi.14659](https://doi.org/10.1111/epi.14659) | Abstract |
| Thurman DJ et al. 2017, *Epilepsia* 58:17 | [10.1111/epi.13604](https://doi.org/10.1111/epi.13604) | Abstract |
| van Hezik-Wester V et al. 2024, *Neurology* 102:e209178 | [10.1212/WNL.0000000000209178](https://doi.org/10.1212/WNL.0000000000209178) | Full |
| van Hezik-Wester V et al. 2026, *Epilepsy Behav* 178:110954 | [10.1016/j.yebeh.2026.110954](https://doi.org/10.1016/j.yebeh.2026.110954) | Abstract |
| Vedu SZP et al. 2026, *Discover Internet of Things* 6:83 | [10.1007/s43926-026-00348-0](https://doi.org/10.1007/s43926-026-00348-0) | Full |

All DOIs above resolved through doi.org on 2026-12-22. PubMed abstracts were read through NCBI E-utilities, and full texts through Europe PMC, PMC or the publisher.
