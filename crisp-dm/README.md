# Project 1: CRISP-DM, Hotel Booking Cancellations

**Methodology:** CRISP-DM (Cross-Industry Standard Process for Data Mining)
**Dataset:** [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) (Antonio, Almeida & Nunes, 2019). 119,390 bookings at a city hotel and a resort hotel in Portugal, with arrivals from July 2015 to August 2017. 37% of the bookings were cancelled. See [`data/`](data/).
**Business question:** At the moment a booking is made, how likely is it to be cancelled? Cancellations leave rooms empty and overbooking to cover them risks turning guests away, so a reliable cancellation score supports overbooking levels, deposit policies and targeted reminders.
**Notebook:** [`crisp_dm_hotel_bookings.ipynb`](crisp_dm_hotel_bookings.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/crisp-dm/crisp_dm_hotel_bookings.ipynb)

The results come from a local run with Python 3.11 and the package versions in [`requirements.txt`](../requirements.txt). On Colab's own servers, newer versions give slightly different numbers; here one close call in section 4.4 can go the other way and change some evaluation results.

## Results

Using only what is known by the end of the day a booking is made:

- **Ranking.** A gradient-boosted model ranks 2017 bookings by cancellation risk with an AUC of **0.79**: it puts a random cancelled booking above a random kept one 79% of the time. Lead time alone reaches 0.66.
- **Overbooking.** In a stylised per-night cost model (an empty room costs 1, a walked guest 1–4 times as much), a simpler **logistic regression** is cheaper: **31–36% less** than each hotel's recent per-night cancellation rate, and 45–49% less than a per-booking flat rate. The boosting model saves 19–25% and 35–40%. Logistic regression was picked for overbooking after the test was seen, so its figures are optimistic.
- **Calibration** was the one pre-set criterion both models failed: they under-predict long-lead resort bookings.
- **Reminders.** 93% of the riskiest bookings are tour-operator blocks, Non Refund or group bookings, where a guest reminder makes no sense. Reminders therefore target the riskiest *individual* bookings, and blocks get a separate test of earlier release terms by agent.

**Decision:** a six-month supervised pilot, not automatic use (notebook 5.3). Details: notebook sections 5.1 and 5.3.

## Scoring app (deployment)

[`app/`](app/) holds a Streamlit app with two pages:

- **Score a booking:** the cancellation risk of a single booking.
- **Plan a night:** a suggested overbooking level for a hotel-night, compared with the flat rate and with what actually happened.

The notebook (6.1) exports the model and checks that the app prepares data exactly as the notebook does.

```bash
pip install -r crisp-dm/app/requirements.txt
streamlit run crisp-dm/app/app.py
```

## Phase checklist

Tasks and outputs follow the CRISP-DM 1.0 reference model. The numbers are notebook sections.

| Phase | Generic task | Expected output | Where |
|---|---|---|---|
| **1. Business Understanding** | Determine business objectives | Background, business objectives, business success criteria | 1.1 ✅ |
| | Assess situation | Inventory of resources; requirements, assumptions and constraints; risks and contingencies; terminology; costs and benefits | 1.2 ✅ |
| | Determine data mining goals | Data mining goals, data mining success criteria | 1.3 ✅ |
| | Produce project plan | Project plan, initial assessment of tools and techniques | 1.4 ✅ |
| **2. Data Understanding** | Collect initial data | Initial data collection report | 2.1 ✅ |
| | Describe data | Data description report | 2.2 ✅ |
| | Explore data | Data exploration report | 2.3 ✅ |
| | Verify data quality | Data quality report (including a timing audit of every column) | 2.4 ✅ |
| **3. Data Preparation** | Select data | Rationale for inclusion/exclusion; booking-date split | 3.1 ✅ |
| | Clean data | Data cleaning report | 3.2 ✅ |
| | Construct data | Derived attributes (`batch_size`, booking date, departure) | 3.3 ✅ |
| | Integrate data | Booking-night table for the cost model | 3.4 ✅ |
| | Format data | Model pipelines, dataset description | 3.5 ✅ |
| **4. Modeling** | Select modeling technique | Modeling technique, modeling assumptions | 4.1 ✅ |
| | Generate test design | Rolling-origin validation over two periods; test set held back | 4.2 ✅ |
| | Build model | Parameter settings, models, model descriptions | 4.3 ✅ |
| | Assess model | Model assessment, revised parameter settings (loop back to Phase 3) | 4.4 ✅ |
| **5. Evaluation** | Evaluate results | Scorecard against the pre-set criteria, cost model, approved model | 5.1 ✅ |
| | Review process | Review of process | 5.2 ✅ |
| | Determine next steps | List of possible actions, decision | 5.3 ✅ |
| **6. Deployment** | Plan deployment | Deployment plan, exported model, scoring app | 6.1 ✅ |
| | Plan monitoring and maintenance | Monitoring and maintenance plan, with a dry run | 6.2 ✅ |
| | Produce final report | Final report; the presentation is the article and video | 6.3 ✅ |
| | Review project | Experience documentation | 6.4 ✅ |

## Data issues and how they were handled

| Issue | Finding | Handling |
|---|---|---|
| Duplicates | 31,994 exact copies. They behave like rooms in one block booking: in 94% of copy groups, all copies have the same outcome. | Kept. The time split keeps copies together, block size becomes an input, and blocks cancel together in the cost model. (2.4, 3.3) |
| Columns recorded after booking | Status, status date, assigned room, parking (no cancelled booking has a parking space), booking changes | Dropped (2.4) |
| Unclear timing / leak risk | Special requests, waiting list, company, country (Portugal cancels 68% vs 2% within the same channel) | Left out. Their effect is measured in 5.1: up to +0.045 AUC, which looks like leakage. |
| Odd Non Refund pattern | 99.4% of these bookings cancelled. They are tour-operator blocks. | Kept. Removing the column changes the AUC by 0.001 (5.1). |
| Errors | 2 impossible prices, 180 bookings with no guests, 4 missing child counts | Fixed or removed (3.2) |

## Critique log

Every phase is reviewed by an isolated LLM critic over several rounds, as described in [`../critic/`](../critic/). Each round's prompt, raw output, changes and verification are in [`critiques/`](critiques/). The table below is generated by `critic/run_critique.py`.

<!-- critique-status:start -->
| Phase | Round 1 | Round 2 | Round 3 | Status | Blind judge prefers |
|---|---|---|---|---|---|
| [1. Business Understanding](critiques/1_business_understanding/) | 8/6/7/8/9 | 9/7/8/9/9 | 9/8/8/9/8 | passed (round 3) | final version (r4_input.md) |
| [2. Data Understanding](critiques/2_data_understanding/) | 9/8/7/9/8 | 9/8/7/8/8 | 9/9/8/9/8 | passed (round 3) | final version (r4_input.md) |
| [3. Data Preparation](critiques/3_data_preparation/) | 8/5/6/8/8 · 1 blocking | 9/7/6/7/8 | 9/8/7/7/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [4. Modeling](critiques/4_modeling/) | 8/6/6/7/7 | 9/7/7/7/8 | 9/8/6/7/8 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [5. Evaluation](critiques/5_evaluation/) | 9/7/7/9/7 | 9/7/6/8/7 | 9/7/7/8/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [6. Deployment](critiques/6_deployment/) | 8/5/6/6/7 · 1 blocking | 8/7/6/7/6 | 8/7/6/7/6 | stopped after 3 rounds, open issues | final version (r4_input.md) |
| [Whole notebook](critiques/0_notebook/) | 9/6/8/8/6 | 9/7/8/8/7 | 9/8/8/9/7 | stopped after 3 rounds, open issues | final version (r4_input.md) |

Scores are methodology coverage / technical soundness / evidence & reasoning / goal alignment & insight / clarity & accessibility, each out of 10 (rubric: [`critic/rubric_scales.md`](../critic/rubric_scales.md)). A phase passes when all five are ≥ 8, there are no blocking issues, the verifier finds no false "fixed" claims, and at least 2 rounds were run (maximum 3).
<!-- critique-status:end -->

## Links

- Medium article: [Predicting hotel cancellations with CRISP-DM](https://medium.com/@arda_58979/predicting-hotel-cancellations-with-crisp-dm-43ee4bec417d)
- YouTube walkthrough: [Link to be added]
