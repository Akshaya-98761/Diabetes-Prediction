# DS Assignment 8: Logistic Regression (Diabetes Dataset)

## Overview
This notebook covers **Exploratory Data Analysis (EDA)** on a diabetes dataset (`as 8 diabetes (1).csv`) as part of Data Science Assignment 8 (Logistic Regression).
🔗 **Live Web App:** [https://diabetes-prediction-d654zyermyp8uvoappwfmkb.streamlit.app/](https://diabetes-prediction-d654zyermyp8uvoappwfmkb.streamlit.app/)

## Dataset Summary
* **File:** `as 8 diabetes (1).csv`
* **Shape:** 768 rows × 9 columns
* **Data Types:** 7 integer columns (`int64`) and 2 floating-point columns (`float64`)
* **Missing Values:** `0` explicit null values across all columns (note: several columns contain `0` values, such as `Glucose`, `BloodPressure`, `SkinThickness`, `Insulin`, and `BMI`, which may represent missing or zero-coded measurements)
* **Target Variable:** `Outcome` (binary classification target with values `0` and `1`)

### Features
| Feature | Data Type | Mean | Min | Max |
| :--- | :--- | :--- | :--- | :--- |
| `Pregnancies` | `int64` | 3.85 | 0.0 | 17.0 |
| `Glucose` | `int64` | 120.89 | 0.0 | 199.0 |
| `BloodPressure` | `int64` | 69.11 | 0.0 | 122.0 |
| `SkinThickness` | `int64` | 20.54 | 0.0 | 99.0 |
| `Insulin` | `int64` | 79.80 | 0.0 | 846.0 |
| `BMI` | `float64` | 31.99 | 0.0 | 67.1 |
| `DiabetesPedigreeFunction` | `float64` | 0.47 | 0.078 | 2.42 |
| `Age` | `int64` | 33.24 | 21.0 | 81.0 |
| `Outcome` | `int64` | 0.35 | 0.0 | 1.0 |

## Notebook Structure
1. **Working Directory Setup:** Sets and verifies the working directory (`D:\akshaya\ds asignments`).
2. **Data Exploration:**
   * **Load Dataset:** Imports `pandas`, `numpy`, `matplotlib`, and `seaborn`, loads `as 8 diabetes (1).csv`, and previews the first 5 rows.
   * **Dataset Information:** Checks dataset shape, column data types/info, and summary statistics (`df.describe()`).
   * **Feature & Summary Inspection:** Lists column names and data types, and notes key summary observations.
   * **Visualizations:**
     * **Histograms:** Plots distributions for all independent numerical features (excluding `Outcome`), highlighting right-skewness in `Insulin` and `DiabetesPedigreeFunction`, zero values, and potential outliers.
     * **Box Plots:** Added as a section (`##### step 2 : Boxplots`) for outlier and spread inspection.

## Prerequisites
* Python 3.x
* `pandas`
* `numpy`
* `matplotlib`
* `seaborn`
* `jupyter`

## Usage
1. Place `as 8 diabetes (1).csv` in your working directory (or update `os.chdir(...)` to match your local path).
2. Open the notebook in Jupyter Notebook or JupyterLab and run the cells sequentially.
## screen shots
### diabetes_prediction_teb

<img width="884" height="401" alt="Screenshot 2026-12-14 164747" src="https://github.com/user-attachments/assets/cd6db141-cb4e-4618-98ed-c39ab2edf794" />
<img width="922" height="410" alt="Screenshot 2026-12-14 164804" src="https://github.com/user-attachments/assets/9b5d3c29-4a01-4a93-b321-1988ad66af44" />
