# CMPE 255 - Assignment 4: Data Science Methodologies

This repository contains my work for CMPE 255 Assignment 4: three end-to-end data science projects, each following one data mining methodology from start to finish.

> **Status:** work in progress. The structure, project plans, datasets, LLM critic workflow and starter Colab notebooks are in place. Analysis, deployment, articles and videos are being added.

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
| Final report | To be added | To be added | To be added |
| Deployment | To be added | To be added | To be added |
| Medium article | [Link to be added] | [Link to be added] | [Link to be added] |
| YouTube walkthrough | [Link to be added] | [Link to be added] | [Link to be added] |

## LLM critique workflow

Every phase of every project is drafted, then reviewed by an LLM critic over several revision rounds. The critic is prompted as a world-renowned authority on the methodology. The prompt templates and the logging format are in [`critic/`](critic/). All LLM-generated code is reviewed and run by hand before it goes into a notebook.

## Running the notebooks

The datasets are included in each project's `data/` folder. To run locally:

```bash
pip install -r requirements.txt
jupyter lab
```

Open each notebook from its own project folder so it finds `data/`. In Colab, use the badges above. With no local `data/` folder, the notebook reads the CSV straight from this repository.
