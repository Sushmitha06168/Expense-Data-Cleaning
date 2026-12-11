
# Expense Data Cleaning and Exploratory Analysis

## 1. Project Description
This project focuses on cleaning and analysing a fictional
expense dataset using Python.

## 2. Technologies Used
- Python
- NumPy
- Pandas
- Matplotlib

## 3. Dataset Description
The dataset contains fictional expense records with
the following columns:
- Date
- Category
- Amount
- Payment Mode

The original dataset includes missing values and
duplicate entries.

## 4. Data Cleaning
The following operations were performed:
- Removed duplicate records.
- Replaced missing categories with Unknown.
- Replaced missing payment modes with Unknown.
- Filled missing amounts using the median.

## 5. Exploratory Data Analysis
Category-wise expense totals were calculated.
A labelled bar chart was generated using Matplotlib.

## 6. Testing
Normal and boundary cases were tested.
The program checks missing values, duplicate records,
non-negative amounts and single-record datasets.

## 7. How to Run
Install the required libraries:

pip install pandas numpy matplotlib

Run the Python file:

python expense_analysis.py

## 8. Observations
The dataset was cleaned successfully.
Category-wise expense totals were calculated
and visualised using a bar chart.

## 9. Limitations
- The dataset contains fictional expense records.
- The analysis is based on a small dataset.
- Results may not represent actual spending behaviour.
