# CMPE 255 - Assignment 4: Data Science Methodologies

This repository contains my work for CMPE 255 Assignment 4: three end-to-end data science projects, each following one data mining methodology from start to finish.

> **Status:** the three notebooks, their deployments and the LLM critique logs are complete. The Medium articles are published (links below); the YouTube videos are still to be added.

## Projects

| Methodology | Folder | Dataset | Problem |
|---|---|---|---|
| **CRISP-DM** | [`crisp-dm/`](crisp-dm/) | [Hotel Booking Demand](https://www.kaggle.com/datasets/jessemostipak/hotel-booking-demand) (119,390 bookings at two hotels in Portugal) | Predict at booking time which bookings will be cancelled, to support overbooking and deposit policies |
| **SEMMA** | [`semma/`](semma/) | [Rain in Australia](https://www.kaggle.com/datasets/jsphyg/weather-dataset-rattle-package) (145,460 daily observations from 49 weather stations) | Predict whether it will rain tomorrow from today's weather observations |
| **KDD** | [`kdd/`](kdd/) | [Spotify Tracks Dataset](https://www.kaggle.com/datasets/maharshipandya/-spotify-tracks-dataset) (114,000 tracks across 114 genres) | Discover which audio characteristics define genres and popularity, and how genres group together |

Each project folder has:
- a README with a phase-by-phase checklist and the known data issues
- a Colab notebook
- the dataset and its source notes in `data/`
- a `critiques/` folder that logs the LLM critique rounds for every phase

## Deliverables

| Deliverable | CRISP-DM | SEMMA | KDD |
|---|---|---|---|
| Colab notebook | [Notebook](crisp-dm/crisp_dm_hotel_bookings.ipynb) | [Notebook](semma/semma_rain_australia.ipynb) | [Notebook](kdd/kdd_spotify_tracks.ipynb) |
| Open in Colab | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/crisp-dm/crisp_dm_hotel_bookings.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/semma/semma_rain_australia.ipynb) | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/korkmaz-arda/cmpe255-assignment4/blob/main/kdd/kdd_spotify_tracks.ipynb) |
| Final report | Notebook section 6.3 | Notebook sections 5.4–5.5 | Notebook section 7.2 |
| Deployment | [Streamlit app](crisp-dm/app/): score a booking, plan a night | [Scoring script](semma/scoring/) for each morning's observations | [Knowledge explorer](kdd/app/) (Streamlit) |
| Medium article | [Article](https://medium.com/@arda_58979/predicting-hotel-cancellations-with-crisp-dm-43ee4bec417d) | [Article](https://medium.com/@arda_58979/will-it-rain-tomorrow-a-semma-project-a2022f509ee9) | [Article](https://medium.com/@arda_58979/kdd-what-114-000-spotify-tracks-say-about-genres-9d633caf59c9) |
| YouTube walkthrough | [Link to be added] | [Link to be added] | [Link to be added] |

## Results in brief

- **CRISP-DM, hotel cancellations:** a boosting model ranks bookings by cancellation risk (AUC 0.79). For overbooking, a logistic regression is cheaper: 31–36% below a fair flat cancellation rate in a stylised cost model. Both models miss on calibration for long-lead resort bookings, so the decision is a supervised pilot.
- **SEMMA, rain tomorrow:** a model using only what is known by 9 am reaches AUC 0.83 on 2016–17, against 0.64 for "rain tomorrow if it rained today", and catches 64% of rainy days against 44%.
- **KDD, Spotify genres:** genres separate on acoustic vs electric sound, energy and vocals; a data-driven genre map agrees only loosely with the human one; within a genre, sound barely predicts popularity.

## LLM critique workflow

Every phase of every project is drafted, then reviewed by an LLM critic over several revision rounds, and finally the whole notebook is reviewed the same way. The critic is prompted as a world-renowned authority on the methodology. An independent verifier checks every claimed fix, and a blind judge compares the first and final versions. The driver, prompts, rubric and logging format are in [`critic/`](critic/). All LLM-generated code is reviewed and run by hand before it goes into a notebook.

## Running the notebooks

The datasets are included in each project's `data/` folder. To run locally:

```bash
pip install -r requirements.txt
jupyter lab
```

Open each notebook from its own project folder so it finds `data/`. In Colab, use the badges above. With no local `data/` folder, the notebook reads the CSV straight from this repository, and downloads any helper code it imports.

The results in the notebooks come from a local run with Python 3.11 and the package versions in `requirements.txt`. On Colab's own servers, newer package versions give slightly different numbers. In the CRISP-DM notebook one close call can go the other way and change some evaluation results (noted in its section 4.4).
