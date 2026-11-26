## 1. Business Understanding

This phase settles what the hotel needs, what a useful model would look like, and how we will know it worked. It comes before any modelling. Every later decision in the notebook should trace back to something written here.

### 1.1 Determine business objectives

**Background**

The data comes from two hotels in Portugal: a resort hotel in the Algarve and a city hotel in Lisbon (Antonio, Almeida & Nunes, 2019). It covers bookings for arrivals between July 2015 and August 2017.

Cancellations are a large, everyday problem for hotels. A cancelled room that can't be resold earns nothing. To protect themselves, hotels **overbook**: they accept more bookings than they have rooms, expecting some to cancel. Overbooking has its own risk. If more guests turn up than expected, the hotel has to **walk** a guest, which means paying for a room at another hotel and losing goodwill.

So overbooking is only as good as the hotel's estimate of how many bookings will cancel. A flat estimate ("about a third of bookings cancel") is crude, because cancellation risk varies a lot from booking to booking. In this data, 37% of all bookings were cancelled. The rate was 42% at the city hotel and 28% at the resort (first look at the data, section 2.1).

**Business objectives**

1. **Set overbooking levels from booking-level risk** instead of one average rate, so fewer rooms go empty and fewer guests are walked.
2. **Target retention actions** (deposits, reminders, flexible-rate offers) at the bookings most likely to cancel, instead of applying them to everyone.
3. **Understand what drives cancellations**, so that policies such as deposit rules can be reviewed with evidence.

**Business success criteria**

These describe success from the hotel's point of view, not the model's:

- **Lower cost.** Overbooking guided by the risk scores leads to a lower combined cost of empty rooms and walked guests than the flat-rate approach. This is measured on bookings from a *later* period than the ones used to build the model (cost model in 1.2).
- **Usable at booking time.** A score can be produced the moment a booking is made, using only what is known then.
- **Explainable.** A revenue manager can see in plain terms why a booking is rated high-risk.

### 1.2 Assess situation

**Inventory of resources**

| Resource | What we have |
|---|---|
| Data | One table of 119,390 bookings, 32 columns, exported from the two hotels' booking systems (Kaggle / TidyTuesday version of the published dataset) |
| People | One analyst (the author). An independent LLM critic reviews every phase. No hotel staff are available. |
| Tools | Python with pandas, scikit-learn, matplotlib and seaborn; Jupyter / Google Colab |
| Compute | A laptop. The data is small enough (17 MB) that nothing heavier is needed. |

**Requirements**

- **R1. Booking-time information only.** The model may only use what is known when the booking is made. Anything recorded later (final status, changes before arrival, the room actually assigned) must be excluded, or it would leak the answer.
- **R2. Probabilities that mean what they say.** Overbooking decisions add up probabilities, so a score of 30% should mean that about 30% of such bookings cancel.
- **R3. Explanations.** The main drivers of risk must be shown in plain language.
- **R4. Reproducible.** The notebook runs end to end from the data in this repository.

**Assumptions**

- **A1.** Behaviour in 2015–2017 is still informative. This is not guaranteed, because the data ends before the COVID-19 pandemic changed travel (see risks).
- **A2.** Each row is one booking as recorded by the hotel. There is no booking ID to confirm this.
- **A3.** The cost figures below are assumptions, because no hotel figures are available. They are treated as adjustable settings and tested over a range.

**Constraints**

- **C1.** No access to the hotels, so objectives and costs can't be confirmed with stakeholders. They are stated openly as assumptions instead.
- **C2.** The data is anonymised and has no booking or guest IDs.
- **C3.** Two hotels in one country, so results may not carry over to other hotels.

**Risks and contingencies**

| Risk | Why it matters | What we will do |
|---|---|---|
| Columns that are filled in after booking (leakage) | The model would look far better than it can be in real use | Check when each column is recorded (2.4) and drop any that aren't known at booking time |
| Duplicate rows | Copies could appear in both training and test data and inflate results | Investigate in 2.4. Remove them, or keep copies together on one side of the split. |
| Behaviour changes over time | A model built on old bookings may not hold for new ones | Test on later bookings than those used for training. Plan monitoring and retraining (Phase 6). |
| Unfair or unlawful use of nationality | Treating guests differently by country can be discriminatory and may breach regulations | Measure what `country` adds, and prefer a model without it unless the gain is large. Document the trade-off. |
| The two hotels behave differently | One model may serve one hotel poorly | Report results per hotel. Consider separate models. |

**Terminology**

| Term | Meaning |
|---|---|
| Cancellation | In this data, `is_canceled = 1` covers both bookings cancelled in advance and **no-shows** (guests who never arrive). Both leave the room empty. |
| Lead time | Days between making the booking and the arrival date |
| ADR (average daily rate) | The average price paid per night for the booking |
| Overbooking | Accepting more bookings than there are rooms, expecting some to cancel |
| Walking a guest | Sending a guest with a booking to another hotel because no room is free, at the hotel's expense |
| Market segment / distribution channel | How the booking arrived: e.g. online travel agency (OTA), offline travel agent or tour operator (TA/TO), direct, corporate, group |
| Deposit type | No Deposit, Non Refund (full prepayment, not refundable), or Refundable |

**Costs and benefits**

Two mistakes cost the hotel money:

- **A cancellation that wasn't expected.** The room may stay empty. Cost: roughly the nightly rate × nights, minus whatever is recovered by reselling the room.
- **An expected cancellation that doesn't happen**, if the hotel overbooked because of it. If the guest arrives to a full hotel, they must be walked. Cost: a room elsewhere plus compensation and lost goodwill, usually more than one empty night.

The real ratio between these two costs is unknown (A3). So it is treated as a setting, and the evaluation (Phase 5) checks whether the model saves money across a range of ratios, not just one guess.

The project itself costs only analyst time. The data and tools are free. The potential benefit is fewer empty rooms, fewer walked guests and better-targeted deposit rules.

### 1.3 Determine data mining goals

The business objectives translate into two data mining goals:

1. **Predict.** For each booking, at the moment it is made, estimate the probability that it will be cancelled (including no-shows). This is a binary classification problem with target `is_canceled`. It serves objectives 1 and 2.
2. **Explain.** Identify the booking characteristics that raise or lower that probability, in a form a revenue manager can read. This serves objective 3.

**Data mining success criteria**

All of these are measured on bookings arriving **after** the period used for training, with every column that isn't known at booking time removed:

| Criterion | Measure | Target |
|---|---|---|
| Ranks risky bookings above safe ones | ROC AUC: the chance that a random cancelled booking gets a higher score than a random kept one (0.5 = guessing, 1 = perfect) | Clearly above two simple baselines: the hotel's average cancellation rate, and a one-variable model using lead time |
| Probabilities are trustworthy (R2) | Calibration curve and Brier score (average squared gap between predicted probability and what happened) | Brier score better than both baselines; calibration curve close to the diagonal |
| Saves money (business link) | Expected cost from the cost model in 1.2 | Lower than the flat-rate approach across the tested cost ratios |
| Explainable (R3) | Top drivers of risk shown and described in plain language | Every top driver is known at booking time and makes business sense |

Targets are set relative to baselines on purpose. With no hotel to agree a fixed number, the honest test is whether the model beats what the hotel could do without it.

### 1.4 Produce project plan

| Phase | Main steps | Key output |
|---|---|---|
| 2. Data Understanding | Load and describe the data; explore cancellation patterns; audit data quality, especially duplicates and when each column is recorded | List of columns allowed at booking time; data quality report |
| 3. Data Preparation | Remove leaking columns; handle duplicates, missing values and odd values; build features; create the time-based split | Clean modelling table and a reusable preprocessing pipeline |
| 4. Modeling | Fit the two baselines, a logistic regression and a gradient-boosted tree model; tune on a validation period | Candidate models with validation results |
| 5. Evaluation | Score the test period; check ranking, calibration, cost savings across cost ratios, results per hotel, and the effect of dropping `country` | Approved model, or a decision to loop back |
| 6. Deployment | Save the pipeline; build a small app that scores a new booking; write the monitoring plan and final report | Scoring app, monitoring plan, final report |

Each phase is reviewed by the independent critic before moving on. If a later phase changes an earlier decision, for example if the leakage audit removes key columns, we loop back and record it.

**Initial assessment of tools and techniques**

- **Logistic regression.** A transparent baseline. Each feature's effect can be read directly.
- **Gradient-boosted trees** (scikit-learn's `HistGradientBoostingClassifier`). These usually perform best on tables like this. They capture interactions (e.g. long lead time *and* no deposit) and handle missing values.
- **Probability calibration** (Platt or isotonic scaling), if the raw scores fail the calibration check.
- **Explanations.** Permutation importance and partial dependence plots, which show how risk changes with one feature at a time.
- **Deployment.** A saved scikit-learn pipeline behind a small Streamlit app.

**Time-based split.** We train on earlier arrivals and test on the latest ones. A random split would mix past and future bookings and overstate how well the model works in practice.
