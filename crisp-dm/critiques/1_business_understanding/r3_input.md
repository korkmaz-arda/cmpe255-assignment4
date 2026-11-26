## 1. Business Understanding

This phase settles what the hotel needs, what a useful model would look like, and how we will know it worked. It comes before any modelling. Every later decision in the notebook should trace back to something written here.

### 1.1 Determine business objectives

**Background**

The data comes from two hotels in Portugal: a resort hotel in the Algarve and a city hotel in Lisbon (Antonio, Almeida & Nunes, 2019). It covers bookings for arrivals between July 2015 and August 2017.

Cancellations are a large, everyday problem for hotels. A cancelled room that can't be resold earns nothing. To protect themselves, hotels **overbook**: they accept more bookings than they have rooms, expecting some to cancel. Overbooking has its own risk. If more guests turn up than expected, the hotel has to **walk** a guest, which means paying for a room at another hotel and losing goodwill.

So overbooking is only as good as the hotel's estimate of how many bookings will cancel. A flat estimate ("about a third of bookings cancel") is crude, because cancellation risk varies a lot from booking to booking. In this data, 37% of all bookings were cancelled. The rate was 42% at the city hotel and 28% at the resort (first look at the data, section 2.1).

**Business objectives**

1. **Set overbooking levels from booking-level risk** instead of one average rate, so fewer rooms go empty and fewer guests are walked.
2. **Prioritise retention actions** (deposits, reminders, flexible-rate offers) on the bookings most likely to cancel, instead of applying them to everyone.
3. **Find the factors associated with cancellation**, to decide which policy changes are worth testing.

The model will learn from bookings made under the hotels' current policies, so it shows *association*, not cause. A high risk score says a booking is likely to cancel. It does not say that a reminder or a deposit would prevent the cancellation. Whether an action works has to be tested, e.g. by trying it on a random half of the high-risk bookings (an A/B test).

**Business success criteria**

These describe success from the hotel's point of view, not the model's:

- **Lower cost.** Overbooking guided by the risk scores leads to a lower combined cost of empty rooms and walked guests than the flat-rate approach. This is measured on bookings made *after* the ones used to build the model (cost model in 1.2).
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
- **A4.** Room capacity per night is not in the data. For the cost model we assume each booking is one room, and that the hotel is full on every night it overbooks. This is the situation in which overbooking matters. It gives a stylised, worst-case comparison, not a forecast of real walks.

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
| Some columns may hold the booking's *final* state, not its state when booked | E.g. `deposit_type` or `adr` could have been updated later. "Non Refund" bookings cancel far more often than common sense suggests, which hints at this. | Treat every column as suspect until checked in 2.4. If a column's timing can't be established, test the model with and without it. |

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

**How the cost is computed.** Walks depend on how many guests turn up on a night compared with the rooms available, not on single bookings. So the comparison is made **per hotel and per night**. The decision each night is how many extra rooms to sell (the overbooking level).

1. **Predict how many rooms will be cancelled.** Take every booking that would occupy a room that night. The model gives each one a cancellation probability, so the number of cancelled rooms is uncertain. It follows the distribution of a sum of independent yes/no events with those probabilities. The flat-rate approach treats every booking the same, using each hotel's cancellation rate in the training period.
2. **Choose the overbooking level.** If walking a guest costs more than an empty room, the hotel should overbook cautiously, i.e. only by a number of rooms it is fairly sure will be cancelled. The cost-minimising level is a well-known result from inventory theory (the "newsvendor" rule). It is the number of cancellations that is exceeded with probability 1 − *q*, where *q* = *c*<sub>empty</sub> / (*c*<sub>walk</sub> + *c*<sub>empty</sub>). At a 3:1 ratio, *q* = 0.25: the hotel overbooks by a number of rooms it is 75% sure will be cancelled. The level is rounded down to whole rooms, in the same way for the model and the flat rate.
3. **Count the mistakes.** If fewer rooms are actually cancelled than the overbooking level, the difference is **walked guests**, each costing *c*<sub>walk</sub>. If more are cancelled, the difference is **empty rooms**, each costing *c*<sub>empty</sub> (about one night's rate).
4. **Add up.** Total cost = walked guests × *c*<sub>walk</sub> + empty rooms × *c*<sub>empty</sub>, summed over all nights in the test period.

The real ratio *c*<sub>walk</sub> : *c*<sub>empty</sub> is unknown (A3). It is tested at 1:1, 2:1, 3:1 and 4:1. Walking a guest usually costs more than an empty room, so the higher ratios are the more realistic ones. Because the rule depends on the ratio, a model that tells safe bookings from risky ones can overbook more precisely than a flat rate at every ratio. That is why the success criterion asks for lower cost at all four.

Two details keep the comparison fair. First, the nights in the test period are also occupied by bookings made *before* the cutoff (1.4). Those bookings were not used for training, so they are scored by the model as well and included in each night's count. Second, treating cancellations as independent ignores group bookings, which tend to cancel together. This makes the predicted uncertainty too small, which is checked in Phase 5.

The project itself costs only analyst time. The data and tools are free. The potential benefit is fewer empty rooms, fewer walked guests and better-targeted deposit rules.

### 1.3 Determine data mining goals

The business objectives translate into two data mining goals:

1. **Predict.** For each booking, at the moment it is made, estimate the probability that it will be cancelled (including no-shows). This is a binary classification problem with target `is_canceled`. It serves objectives 1 and 2.
2. **Explain.** Identify the booking characteristics associated with higher or lower risk, in a form a revenue manager can read. This serves objective 3. These are associations, not causes (see 1.1).

**Data mining success criteria**

All of these are measured on bookings **made after** the training period (split described in 1.4), with every column that isn't known at booking time removed. The targets are fixed now, before any modelling, so they can't be bent to fit the results later:

| Criterion | Measure | Target |
|---|---|---|
| Ranks risky bookings above safe ones | ROC AUC: the chance that a random cancelled booking gets a higher score than a random kept one (0.5 = guessing, 1 = perfect) | At least **0.05 above** the better of two simple baselines (each hotel's training-period cancellation rate; a one-variable model using lead time), and the lead must not be luck. We check this by resampling the test data many times: the lead must hold in 95% of resamples. Whole arrival weeks are resampled together, because bookings in the same week (and in the same group) are not independent. |
| Probabilities are trustworthy (R2) | Brier score (average squared gap between predicted probability and outcome) and a calibration check: test bookings are split into 10 equal-sized groups by predicted risk, and each group's actual cancellation rate is compared with its average prediction | Brier score lower than both baselines. In every group, the actual rate is within **5 percentage points** of the prediction, or within the group's 95% sampling margin if that is wider, so that a well-calibrated model doesn't fail by chance. |
| Saves money (business link) | Total cost from the per-night cost model in 1.2 | Lower than the flat-rate approach at **every** tested cost ratio (1:1 to 4:1) |
| Explainable (R3) | The features that matter most, described in plain language | For each top feature: (a) the 2.4 audit confirms it is known at booking time; (b) a one-line mechanism explains its effect (e.g. "longer lead time → more time for plans to change"). An effect in an implausible direction is treated as a warning sign of leakage and triggers a re-check, not a story. |

Targets are set relative to baselines on purpose. With no hotel to agree a fixed number, the honest test is whether the model beats what the hotel could do without it.

### 1.4 Produce project plan

| Phase | Main steps | Key output | Effort | Depends on / decision point |
|---|---|---|---|---|
| 2. Data Understanding | Load and describe the data; explore cancellation patterns; audit data quality, especially duplicates and when each column is recorded | List of columns allowed at booking time; data quality report | 1–2 days | **Gate:** Phase 3 starts only once the column audit (2.4) is done |
| 3. Data Preparation | Remove leaking columns; handle duplicates, missing values and odd values; build features; create the time-based split | Clean modelling table and a reusable preprocessing pipeline | 1 day | Needs the 2.4 column list |
| 4. Modeling | Fit the two baselines, a logistic regression and a gradient-boosted tree model; tune on a validation period | Candidate models with validation results | 1–2 days | **Decision:** if no model beats the baselines on validation, loop back to Phase 3 (features) |
| 5. Evaluation | Score the test period; check ranking, calibration, cost across ratios, results per hotel, and the effect of dropping `country` | Approved model, or a decision to loop back | 1 day | **Decision:** approve only if the 1.3 criteria are met; otherwise loop back to Phase 3 or 4, or revisit the goals |
| 6. Deployment | Save the pipeline; build a small app that scores a new booking; write the monitoring plan and final report | Scoring app, monitoring plan, final report | 1–2 days | Needs an approved model from Phase 5 |

Each phase also goes through two or three rounds of independent critique (about half a day per phase). Any loop-back is recorded where it happens.

**Initial assessment of tools and techniques**

- **Logistic regression.** A transparent baseline. Each feature's effect can be read directly.
- **Gradient-boosted trees** (scikit-learn's `HistGradientBoostingClassifier`). Tree ensembles are generally the strongest models on medium-sized tables like this one; Grinsztajn, Oyallon & Varoquaux (2022) benchmark this. They capture interactions (e.g. long lead time *and* no deposit) and handle missing values.
- **Probability calibration**, if the raw scores fail the calibration check. Platt or isotonic scaling re-maps raw scores so that "30%" really means about 30% of such bookings cancel.
- **Explanations.** Permutation importance measures how much the model's accuracy drops when one column is shuffled, i.e. how much the model relies on it. Partial dependence plots show how predicted risk changes as one feature changes.
- **Deployment.** A saved scikit-learn pipeline behind a small Streamlit app.

**Time-based split.** The model will score bookings when they are made, so the split uses the **booking date** (arrival date − lead time), not the arrival date. We pick a cutoff date. The training set contains bookings made **and** arriving before it, so every training label was already known at the cutoff. Bookings made before the cutoff but arriving after it are left out of training, because their outcome wasn't known yet. Bookings made after the cutoff form the validation and test sets. A random split would mix past and future and overstate real-world performance.

The same boundary rule applies between the validation and test sets.

One limitation of the data: it only contains arrivals from July 2015 to August 2017, which cuts off bookings at both ends. Bookings made near the end of the data include only short-lead-time stays, because long-lead stays made then would arrive after the data ends. The earliest arrivals include only long-lead bookings made before the data starts. Training bookings that are close to the cutoff are also skewed towards short lead times. In Phase 3 we will compare the lead-time distributions of the training, validation and test sets before fixing the cutoff. If the skew is large, we will start the training window later or report results by lead-time band.
