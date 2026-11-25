# Project 1: CRISP-DM, Hotel Booking Cancellations

**Methodology:** CRISP-DM (Cross-Industry Standard Process for Data Mining)
**Dataset:** [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) (Antonio, Almeida & Nunes, 2019). 119,390 bookings at a city hotel and a resort hotel in Portugal, with arrivals from July 2015 to August 2017. 37% of the bookings were cancelled. See [`data/`](data/).
**Business question:** At the moment a booking is made, how likely is it to be cancelled? Cancellations leave rooms empty and overbooking to cover them risks turning guests away, so a reliable cancellation score supports overbooking levels, deposit policies and targeted reminders.
**Notebook:** [`crisp_dm_hotel_bookings.ipynb`](crisp_dm_hotel_bookings.ipynb) · [Open in Colab](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/crisp-dm/crisp_dm_hotel_bookings.ipynb)

## Phase checklist

Tasks and outputs follow the CRISP-DM 1.0 reference model.

| Phase | Generic task | Expected output | Status |
|---|---|---|---|
| **1. Business Understanding** | Determine business objectives | Background, business objectives, business success criteria | ⬜ |
| | Assess situation | Inventory of resources; requirements, assumptions and constraints; risks and contingencies; terminology; costs and benefits | ⬜ |
| | Determine data mining goals | Data mining goals, data mining success criteria | ⬜ |
| | Produce project plan | Project plan, initial assessment of tools and techniques | ⬜ |
| **2. Data Understanding** | Collect initial data | Initial data collection report | 🟡 data loads, report pending |
| | Describe data | Data description report | ⬜ |
| | Explore data | Data exploration report | ⬜ |
| | Verify data quality | Data quality report | ⬜ |
| **3. Data Preparation** | Select data | Rationale for inclusion/exclusion | ⬜ |
| | Clean data | Data cleaning report | ⬜ |
| | Construct data | Derived attributes, generated records | ⬜ |
| | Integrate data | Merged data | ⬜ |
| | Format data | Reformatted data, dataset description | ⬜ |
| **4. Modeling** | Select modeling technique | Modeling technique, modeling assumptions | ⬜ |
| | Generate test design | Test design (time-based: train on earlier arrivals, test on later ones) | ⬜ |
| | Build model | Parameter settings, models, model descriptions | ⬜ |
| | Assess model | Model assessment, revised parameter settings | ⬜ |
| **5. Evaluation** | Evaluate results | Assessment against business success criteria (cost-based), approved models | ⬜ |
| | Review process | Review of process | ⬜ |
| | Determine next steps | List of possible actions, decision | ⬜ |
| **6. Deployment** | Plan deployment | Deployment plan (preprocessing + model served as a scoring app) | ⬜ |
| | Plan monitoring and maintenance | Monitoring and maintenance plan (drift, retraining triggers) | ⬜ |
| | Produce final report | Final report, final presentation | ⬜ |
| | Review project | Experience documentation | ⬜ |

Legend: ⬜ not started · 🟡 in progress · ✅ done

## Known data issues to address

These were found in a first pass over the data. Each will be examined in Data Understanding and handled in Data Preparation.

- **Duplicates:** 31,994 rows (27%) are exact copies of another row. The data has no booking ID, so it is unclear whether these are true duplicates or identical bookings, for example rooms in a group booking.
- **Columns that are not known at booking time:**
  - `reservation_status` and `reservation_status_date` record the outcome itself.
  - `booking_changes` counts changes up to check-in or cancellation.
  - `assigned_room_type` is set at check-in: only 5.4% of bookings with a different assigned room were cancelled, against 41.6% of the rest.
  - `country` may only be confirmed at check-in: bookings from Portugal cancel at 56.6%, against 23.6% for other countries.
- **Implausible patterns:** 99.4% of "Non Refund" deposit bookings were cancelled. 1,960 bookings have an average daily rate (`adr`) of 0 or less.
- **Missing values:** `company` (94%), `agent` (14%), `country` (488 rows), `children` (4 rows).

## Critique log

Critique rounds for each phase are saved in [`critiques/`](critiques/). The process is described in [`../critic/`](../critic/).

| Phase | Round 1 | Round 2 | Round 3 | Final |
|---|---|---|---|---|
| Business Understanding | | | | |
| Data Understanding | | | | |
| Data Preparation | | | | |
| Modeling | | | | |
| Evaluation | | | | |
| Deployment | | | | |

## Links

- Medium article: [Link to be added]
- YouTube walkthrough: [Link to be added]
