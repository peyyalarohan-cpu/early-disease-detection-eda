import pandas as pd
import numpy as np

# Load dataset
df = pd.read_csv("Enhanced_Lab_test_dataset.csv")

# Normalize gender values
df['Gender'] = df['Gender'].str.upper() # M/F

# -----------------------------
# AGE + GENDER LIMIT FUNCTIONS
# -----------------------------

def get_hemo_range(age, gender):
    if age >= 18 and age < 60:  # Adults
        return (13.5, 17.5) if gender == "MALE" else (12.0, 15.5)
    elif age >= 60:
        return (12.6, 17.4) if gender == "MALE" else (11.7, 15.3)
    elif age >= 12:
        return (12.0, 16.0) if gender == "MALE" else (11.0, 15.0)
    elif age >= 5:
        return (11.5, 15.5)
    else:
        return (10.5, 13.5)

def get_rbc_range(age, gender):
    if age >= 18:
        return (4.5, 5.9) if gender == "MALE" else (4.0, 5.2)
    elif age >= 12:
        return (4.0, 5.2)
    elif age >= 5:
        return (4.0, 5.2)
    else:
        return (3.9, 5.3)

def get_wbc_range(age):
    if age >= 18:
        return (3800, 11000)
    elif age >= 5:
        return (5000, 14000)
    elif age >= 1:
        return (6000, 17000)
    else:
        return (9000, 30000)

def get_ast_range(age, gender):
    if age >= 18:
        return (10, 40) if gender == "MALE" else (10, 35)
    elif age >= 5:
        return (10, 36)
    else:
        return (10, 36)

def get_alt_range(age, gender):
    if age >= 18:
        return (7, 55) if gender == "MALE" else (7, 45)
    elif age >= 5:
        return (8, 30)
    else:
        return (8, 30)

def get_chol_range(age):
    if age >= 60:
        return (0, 220)
    elif age >= 18:
        return (0, 200)
    else:
        return (0, 170)

def get_spirometry_range(age, gender):
    if age >= 18:
        return (3.5, 5.0) if gender == "MALE" else (2.5, 3.8)
    elif age >= 60:
        return (2.8, 4.2) if gender == "MALE" else (2.0, 3.2)
    elif age >= 5:
        return (1.5, 3.0)
    else:
        return (1.0, 2.0)

def get_creatinine_range(age, gender):
    if age >= 18:
        return (0.74, 1.35) if gender == "MALE" else (0.59, 1.04)
    elif age >= 5:
        return (0.3, 0.7)
    else:
        return (0.2, 0.6)

def get_glucose_range(age):
    if age >= 60:
        return (70, 110)
    elif age >= 18:
        return (70, 99)
    else:
        return (70, 105)

def get_lipase_range(age):
    if age >= 18:
        return (13, 60)
    elif age >= 60:
        return (13, 65)
    else:
        return (15, 57)

def get_troponin_range(age):
    if age >= 18:
        return (0, 0.04)
    elif age >= 60:
        return (0, 0.05)
    else:
        return (0, 0.01)

# -------------------------------------------------------
# FUNCTION TO CHECK IF LAB VALUE IS OUTSIDE NORMAL RANGE
# -------------------------------------------------------

def is_out_of_range(value, min_v, max_v):
    if pd.isna(value):
        return False
    return not (min_v <= value <= max_v)

# -----------------------------------------
# APPLY CLEANING TO ALL ROWS
# -----------------------------------------

rows_to_drop = []

for idx, row in df.iterrows():
    age = row['Age']
    gender = row['Gender']

    checks = [
        ("Hemoglobin", get_hemo_range(age, gender)),
        ("RBC", get_rbc_range(age, gender)),
        ("WBC", get_wbc_range(age)),
        ("AST", get_ast_range(age, gender)),
        ("ALT", get_alt_range(age, gender)),
        ("Cholestrol", get_chol_range(age)),
        ("Spirometry", get_spirometry_range(age, gender)),
        ("Creatinine", get_creatinine_range(age, gender)),
        ("Glucose", get_glucose_range(age)),
        ("Lipase", get_lipase_range(age)),
        ("Troponin", get_troponin_range(age)),
    ]

    for col, (low, high) in checks:
        if is_out_of_range(row[col], low, high):
            rows_to_drop.append(idx)
            break

# Remove invalid rows
df_cleaned = df.drop(rows_to_drop)

print(df_cleaned.count())

# Save output
df_cleaned.to_csv("Filtered_data.csv", index=False)

print(f"Total removed rows: {len(rows_to_drop)}")
