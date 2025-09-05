<<<<<<< HEAD
# AndroidPlayProject
Google Play Store Analysis Project
=======
# Unveiling the Android App Market: Analyzing Google Play Store Data

**Dataset:** Google Play Store (apps metadata) + User Reviews (for sentiment)  
**Goal:** Clean, categorize, and visualize Google Play Store data to understand app market dynamics and user sentiment.

## Problem Statement
Mobile app ecosystems evolve rapidly. Builders and business stakeholders need clear, data-driven insights on **which categories grow**, **what drives ratings and installs**, and **how pricing and app size relate to quality and popularity**.  
This project analyzes the Google Play Store to uncover patterns across **categories**, **ratings**, **installs**, **price**, and **reviews sentiment**—to guide **product, marketing, and monetization** decisions.

## Key Objectives
1. **Data Preparation**: Clean and standardize data types for accuracy (e.g., `Installs`, `Price`, `Size`, `Rating`, dates).
2. **Category Exploration**: Analyze distribution of apps and share of installs across categories.
3. **Metrics Analysis**: Study trends in ratings, sizes, pricing, and popularity; test relationships (e.g., price vs. rating, size vs. rating).
4. **Sentiment Analysis**: Use the Reviews dataset to quantify user sentiment and link it to ratings and installs.
5. **Interactive Visualizations**: Build plots and dashboards for exploration (Matplotlib for base charts; Plotly for interactivity in notebooks).
6. **Skill Integration**: Apply principles from “Understanding Data Visualization” to choose effective chart types, labeling, and storytelling.

## Research Questions & Hypotheses
- **RQ1:** Which categories dominate the market by **count of apps** and **estimated installs**?  
  **H1:** A few categories (e.g., **GAME**, **TOOLS**, **PRODUCTIVITY**) account for most installs.
- **RQ2:** How do **ratings** vary by category and pricing model (free vs. paid)?  
  **H2:** Paid apps may have slightly **higher average ratings** but **lower installs**.
- **RQ3:** Does **app size** correlate with **rating** or **installs**?  
  **H3:** Very large apps (e.g., heavy games) may score **higher installs** but not necessarily higher ratings.
- **RQ4:** What **pricing bands** exist, and how do they relate to **ratings** and **installs**?
- **RQ5:** What is the **sentiment** of user reviews across categories, and how does sentiment map to **ratings**?

## Datasets (Typical Schema)
**play_store_apps.csv** (sample columns):
- `App`, `Category`, `Rating`, `Reviews`, `Size`, `Installs`, `Type` (Free/Paid), `Price`, `Content Rating`, `Genres`,
  `Last Updated`, `Current Ver`, `Android Ver`

**user_reviews.csv** (sample columns):
- `App`, `Translated_Review`, `Sentiment` (Positive/Negative/Neutral), `Sentiment_Polarity`, `Sentiment_Subjectivity`

> Replace file names if your dataset differs. Put files in `data/`.

## Project Structure
```
AndroidPlayProject/
├─ data/                 # place raw CSVs here
├─ figures/              # auto-saved plots
├─ notebooks/
│  └─ 01_eda.ipynb       # run this first
├─ reports/
│  └─ findings.md        # add your insights here
├─ src/
│  ├─ cleaning.py        # cleaning utilities
│  └─ viz.py             # reusable plotting helpers
└─ requirements.txt
```

## Quickstart
1. **Add data** to `data/` (e.g., `play_store_apps.csv`, `user_reviews.csv`).
2. Open `notebooks/01_eda.ipynb` and run cells top-to-bottom.
3. Export figures to `figures/` and summarize insights in `reports/findings.md`.

## Core KPIs
- **Installs by Category** (share and rank)
- **Average Rating by Category** (and distribution)
- **Free vs. Paid** app splits and performance
- **Price Bands** and their relation to rating/installs
- **Sentiment by Category** and correlation to rating

## Visualization Plan (apply good viz practices)
- **Categorical distributions**: bar charts (sorted, labeled, clear titles)
- **Density/Distribution**: histograms / KDE (for ratings, price, size)
- **Relationships**: scatter plots (e.g., size vs. rating), box plots (rating by category)
- **Time trends**: if last-updated timestamps allow, trends by year/quarter
- **Interactivity**: dropdowns for category filtering, hover tooltips with app details

## Reproducibility
- Use `src/cleaning.py` for transformations.
- Keep random seeds stable for sampling or train/test splits if modeling.
- Document any manual decisions in `reports/findings.md`.

## License & Attribution
Use the dataset under its provided license (e.g., Kaggle terms). This repository is for educational and analytical purposes.
>>>>>>> 3f46a1d (Initial commit: Android Play Store project cleaned and visualized)
