import pandas as pd
import numpy as np

# Load Data
try:
    df = pd.read_excel("Filtered_Diabetes_Heart_Hypertension.xlsx", sheet_name='Main_Dataset_Filtered')
except FileNotFoundError:
    print("Error: 'Filtered_Diabetes_Heart_Hypertension.xlsx' not found.")
    exit()

# Fill NaN
df['Allergies'] = df['Allergies'].fillna('No Allergy')

# Function definitions (copied from generate_eda_report.py to ensure consistency)
def glucose_range(value):
    try:
        value = int(value)
    except:
        return "Na"
    if 70 <= value <= 99:
        return "Normal"
    elif 100 <= value <= 125:
        return "Prediabetic"
    elif 126 <= value <= 200:
        return "Diabetic"
    else:
        return "Out of Range"

def cholestrol_range(value):
    try:
        value = float(value)
    except:
        return "Na"
    if 125 <= value <= 200:
        return "Normal"
    elif 200 <= value <= 239:
        return "Prediabetic"
    elif 240 <= value <= 300:
        return "Diabetic"
    elif 150 <= value <= 200:
        return "Post-Diabetic"
    else:
        return "Out of Range"

def rbc_range(value):
    try:
        value = float(value)
    except:
        return "Na"
    if 4.2 <= value <= 5.9:
        return "Normal"
    elif 5.9 <= value <= 6.2:
        return "Prediabetic"
    elif 6.2 <= value <= 7:
        return "Diabetic"
    elif 4.5 <= value <= 6:
        return "Post-Diabetic"
    else:
        return "Out of Range"

def wbc_range(value):
    try:
        value = float(value)
    except:
        return "Na"
    if 4500 <= value <= 11000:
        return "Normal"
    elif 11000 <= value <= 13000:
        return "Prediabetic"
    elif 13000 <= value <= 18000:
        return "Diabetic"
    elif 5000 <= value <= 11500:
        return "Post-Diabetic"
    else:
        return "Out of Range"

# Apply ranges
df["GlucoseRange"] = df["Glucose"].apply(glucose_range)
df["CholestrolRange"] = df["Cholestrol"].apply(cholestrol_range)
df["RBCRange"] = df["RBC"].apply(rbc_range)
df["WBCRange"] = df["WBC"].apply(wbc_range)

print("--- Glucose Range vs Age ---")
print(df.groupby('GlucoseRange')['Age'].describe()[['count', 'mean', 'std', 'min', '50%', 'max']])
print("\n")

print("--- Glucose Range vs Disease ---")
print(pd.crosstab(df['GlucoseRange'], df['Disease'], normalize='columns') * 100) # Percentage column-wise
print("\n")
print(pd.crosstab(df['GlucoseRange'], df['Disease'])) # Raw counts
print("\n")

print("--- Glucose Range vs Smoking_Status ---")
print(pd.crosstab(df['GlucoseRange'], df['Smoking_Status'], normalize='columns') * 100)
print("\n")

print("--- Glucose Range vs Alcohol_Use ---")
print(pd.crosstab(df['GlucoseRange'], df['Alcohol_Use'], normalize='columns') * 100)
print("\n")

print("--- Cholesterol Range vs Disease ---")
print(pd.crosstab(df['CholestrolRange'], df['Disease'], normalize='columns') * 100)
print("\n")

print("--- RBC Range vs Disease ---")
print(pd.crosstab(df['RBCRange'], df['Disease'], normalize='columns') * 100)
print("\n")

print("--- WBC Range vs Disease ---")
print(pd.crosstab(df['WBCRange'], df['Disease'], normalize='columns') * 100)
print("\n")
