# ==========================================
# MEDICAL APPOINTMENT NO SHOWS
# DATA CLEANING PROJECT
# ==========================================

# STEP 1 - IMPORT LIBRARIES

import pandas as pd
import numpy as np

# STEP 2 - LOAD DATASET

print("Loading dataset...")

df = pd.read_csv("data/KaggleV2-May-2016.csv")

print("Dataset loaded successfully!")
print()

# STEP 3 - DISPLAY FIRST 5 ROWS

print(df.head())
print()

# STEP 4 - CHECK SHAPE

print("Dataset Shape:")
print(df.shape)
print()

# STEP 5 - COLUMN NAMES

print("Column Names:")
print(df.columns)
print()

# STEP 6 - CHECK DATA TYPES

print("Data Types:")
print(df.dtypes)
print()

# STEP 7 - CHECK MISSING VALUES

print("Missing Values:")
print(df.isnull().sum())
print()

# STEP 8 - REMOVE DUPLICATES

duplicates = df.duplicated().sum()

print("Duplicate Rows:", duplicates)

df = df.drop_duplicates()

print("Duplicates Removed!")
print()

# STEP 9 - STANDARDIZE COLUMN NAMES

df.columns = df.columns.str.lower()

print("Column names standardized!")
print(df.columns)
print()

# STEP 10 - CONVERT DATE COLUMNS

df['scheduledday'] = pd.to_datetime(df['scheduledday'])

df['appointmentday'] = pd.to_datetime(df['appointmentday'])

print("Date conversion completed!")
print()

# STEP 11 - FIX TEXT VALUES

df['gender'] = df['gender'].str.upper()

df['no-show'] = df['no-show'].str.upper()

print("Text values standardized!")
print()

# STEP 12 - REMOVE INVALID AGES

invalid_age = df[df['age'] < 0]

print("Invalid Ages:", invalid_age.shape[0])

df = df[df['age'] >= 0]

print("Negative ages removed!")
print()

# STEP 13 - FEATURE ENGINEERING

df['waiting_days'] = (
    df['appointmentday'] -
    df['scheduledday']
).dt.days

# Remove negative waiting days
df = df[df['waiting_days'] >= 0]

print("Waiting days feature created!")
print()

# STEP 14 - FINAL CHECK

print("Final Dataset Shape:")
print(df.shape)
print()

# STEP 15 - SAVE CLEANED DATASET

df.to_csv(
    "output/cleaned_medical_dataset.csv",
    index=False
)

print("Cleaned dataset saved!")
print()

# STEP 16 - CREATE SUMMARY REPORT

summary = f"""
==================================
DATA CLEANING SUMMARY
==================================

Dataset:
Medical Appointment No Shows

Tasks Performed:
----------------
1. Removed duplicates
2. Converted date columns
3. Standardized text values
4. Removed invalid ages
5. Created waiting_days feature

Final Shape:
{df.shape}

Project completed successfully!
"""

with open(
    "output/summary_report.txt",
    "w"
) as file:
    file.write(summary)

print(summary)

print("PROJECT FINISHED SUCCESSFULLY!")