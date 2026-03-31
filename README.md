# Retirement and Financial Stress: Causal Evidence from the Fornero Reform

This repository contains an econometric analysis of the causal impact of retirement on perceived financial stress, using the **Italian 2011 "Fornero" Pension Reform** as a quasi-natural experiment.

## 📌 Project Overview
Does retirement lead to financial hardship? This study addresses the endogeneity of the retirement decision by using the statutory retirement delay imposed by the Fornero Reform as an **Instrumental Variable (IV)**.

### Key Results:
- **Causal Effect:** Transitioning to retirement significantly increases financial stress by **0.53 points** (on a 1-4 scale).
- **First-Stage Validity:** The reform created a sharp discontinuity in retirement probability for cohorts born from 1952 onwards (**F-statistic: 154.43**).
- **Policy Implication:** The findings highlight the "pension shock" caused by the transition to the Notional Defined Contribution (NDC) system in Italy.

## 📊 Visualizations

### 1. The Fornero Reform Impact (First Stage)
The plot shows how the reform effectively delayed retirement for the affected cohorts.
![First Stage](output/Figure_1.2.png)

### 2. Main Estimates (IV-2SLS)
The regression results confirm a statistically significant increase in financial pressure.
![IV Table](output/Table_5.1.png)

### 3. Financial Stress Trend by Cohort
![Financial Stress Plot](output/Figure_2.png)

## 🛠️ Tech Stack & Methodology
- **Language:** Python
- **Key Libraries:** `Pandas` for data wrangling, `Linearmodels` for 2SLS estimation, `Seaborn/Matplotlib` for visualizations.
- **Model:** Instrumental Variables (IV-2SLS) with birth-cohort and gender-specific instruments.

## 📂 Repository Structure
- `notebooks/`: Python scripts and Jupyter notebooks with the full analysis.
- `output/`: High-resolution figures and regression tables.
- `requirements.txt`: List of Python dependencies.

## ⚠️ Data Note
**Original SHARE microdata are not included** due to licensing and privacy restrictions. Researchers can request access to the dataset at [share-project.org](https://www.share-project.org/). To replicate the study, place `easyshare_use.dta` in a local `/data` folder.