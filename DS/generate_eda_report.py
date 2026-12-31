from math import nan
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Create images directory
if not os.path.exists('eda_images'):
    os.makedirs('eda_images')

# Initialize Report Content
report_content = "# Detailed EDA Report\n\n"

# Load Data
try:
    df = pd.read_excel("Filtered_Diabetes_Heart_Hypertension.xlsx", sheet_name='Main_Dataset_Filtered')
except FileNotFoundError:
    print("Error: 'Filtered_Diabetes_Heart_Hypertension.xlsx' not found.")
    exit()

report_content += "## Dataset Overview\n\n"
report_content += f"- **Shape**: {df.shape}\n"
report_content += f"- **Columns**: {', '.join(df.columns)}\n\n"

# Cleaning
df['Allergies'] = df['Allergies'].fillna('No Allergy')

colors = sns.color_palette('pastel')

# --- Allergies Analysis ---
report_content += "## Allergies Analysis\n\n"

for i, allergy in enumerate(df['Allergies'].unique()):
    allergy_df = df[df['Allergies'] == allergy]
    plt.figure()
    plt.title(f'Disease Distribution for {allergy}')
    counts = allergy_df['Disease'].value_counts()
    plt.pie(counts, labels=counts.index, autopct='%1.1f%%', colors=colors)
    filename = f'eda_images/allergy_pie_{i}.png'
    plt.savefig(filename)
    plt.close()
    
    report_content += f"### Disease Distribution for {allergy}\n"
    report_content += f"![{allergy}]({filename})\n\n"
    report_content += "**Analysis:**\n"
    for disease, count in counts.items():
        percentage = (count / counts.sum()) * 100
        report_content += f"- **{disease}**: {count} ({percentage:.1f}%)\n"
    report_content += "\n"

# Countplot Allergies
plt.figure()
sns.countplot(x=df['Allergies'])
plt.title('Distribution of Allergies')
plt.savefig('eda_images/allergies_count.png')
plt.close()
report_content += "### Overall Allergies Distribution\n"
report_content += "![Allergies Distribution](eda_images/allergies_count.png)\n\n"
report_content += "**Analysis:**\n"
counts = df['Allergies'].value_counts()
for allergy, count in counts.items():
    report_content += f"- **{allergy}**: {count}\n"
report_content += "\n"

# Diseases for Allergies vs No Allergy
allAllergies = df[df['Allergies'] != 'No Allergy']
plt.figure()
sns.countplot(x=allAllergies['Disease'])
plt.title('Diseases in Patients with Allergies')
plt.savefig('eda_images/disease_with_allergies.png')
plt.close()

report_content += "### Diseases in Patients with Allergies\n"
report_content += "![Diseases with Allergies](eda_images/disease_with_allergies.png)\n\n"
report_content += "**Analysis:**\n"
counts = allAllergies['Disease'].value_counts()
for disease, count in counts.items():
    report_content += f"- **{disease}**: {count}\n"
report_content += "\n"


noAllergies = df[df['Allergies'] == 'No Allergy']
plt.figure()
sns.countplot(x=noAllergies['Disease'])
plt.title('Diseases in Patients with No Allergies')
plt.savefig('eda_images/disease_no_allergies.png')
plt.close()

report_content += "### Diseases in Patients with No Allergies\n"
report_content += "![Diseases No Allergies](eda_images/disease_no_allergies.png)\n\n"
report_content += "**Analysis:**\n"
counts = noAllergies['Disease'].value_counts()
for disease, count in counts.items():
    report_content += f"- **{disease}**: {count}\n"
report_content += "\n"


# Lab Values vs Allergies
report_content += "### Lab Values Distribution by Allergies\n"
for i, labvalue in enumerate(df.columns[3:14]):
    # Using boxplot instead of catplot for easier saving/sizing in loop without FacetGrid complexity
    plt.figure(figsize=(10, 6))
    sns.boxplot(data=df, x='Allergies', y=labvalue) 
    plt.title(f'{labvalue} vs Allergies')
    filename = f'eda_images/lab_val_allergy_{i}.png'
    plt.savefig(filename)
    plt.close()
    
    report_content += f"#### {labvalue} vs Allergies\n"
    report_content += f"![{labvalue}](file:///{os.getcwd().replace(os.sep, '/')}/{filename})\n\n"
    report_content += "**Analysis:**\n"
    stats = df.groupby('Allergies')[labvalue].describe()[['mean', '50%', 'std']]
    report_content += stats.to_markdown() + "\n\n"


# --- Age Analysis ---
report_content += "## Age Analysis\n\n"
ageRangedf = df.copy()
ageRangedf['AgeRange'] = pd.cut(
    ageRangedf['Age'],
    bins=[0, 18, 30, 45, 60, 200],
    labels=['0-18', '19-30', '31-45', '46-60', '60+']
)

# Diagnosis Status by Age Range
plt.figure()
ageRangedf.groupby(['AgeRange', 'Diagnosis_Status']).size().unstack().plot(kind='bar')
plt.title('Diagnosis Status by Age Range')
plt.tight_layout()
plt.savefig('eda_images/diagnosis_by_age.png')
plt.close()

report_content += "### Diagnosis Status by Age Range\n"
report_content += "![Diagnosis by Age](eda_images/diagnosis_by_age.png)\n\n"
report_content += "**Analysis:**\n"
counts = ageRangedf.groupby(['AgeRange', 'Diagnosis_Status']).size().unstack()
report_content += counts.to_markdown() + "\n\n"

# Allergies by Age Range
plt.figure()
ageRangedf.groupby(['AgeRange', 'Allergies']).size().unstack().plot(kind='bar')
plt.title('Allergies by Age Range')
plt.tight_layout()
plt.savefig('eda_images/allergies_by_age.png')
plt.close()

report_content += "### Allergies by Age Range\n"
report_content += "![Allergies by Age](eda_images/allergies_by_age.png)\n\n"
report_content += "**Analysis:**\n"
counts = ageRangedf.groupby(['AgeRange', 'Allergies']).size().unstack()
report_content += counts.to_markdown() + "\n\n"


# --- Diabetes Health Metrics Analysis ---
report_content += "## Diabetes Health Metrics Analysis\n\n"

# Glucose
def glucose_range(value):
    value = int(value)
    if 70 <= value <= 99:
        return "Normal"
    elif 100 <= value <= 125:
        return "Prediabetic"
    elif 126 <= value <= 200:
        return "Diabetic"
    else:
        return "Out of Range"

df["GlucoseRange"] = df["Glucose"].apply(glucose_range)

# Glucose Violin Plots
for factor in ['Age', 'Disease', 'Smoking_Status', 'Alcohol_Use']:
    plt.figure(figsize=(10,6))
    sns.violinplot(data=df, y="GlucoseRange", x=factor)
    plt.title(f'Glucose Range vs {factor}')
    filename = f'eda_images/glucose_vs_{factor}.png'
    plt.savefig(filename)
    plt.close()
    
    report_content += f"### Glucose Range vs {factor}\n"
    report_content += f"![Glucose vs {factor}]({filename})\n\n"

# Glucose Grouped Bar
df['AgeRange'] = pd.cut(df['Age'], bins=[0, 18, 30, 45, 60, 200], labels=['0-18', '19-30', '31-45', '46-60', '60+'])
plt.figure()
df.groupby(['AgeRange', 'GlucoseRange']).size().unstack().plot(kind='bar')
plt.tight_layout()
plt.savefig('eda_images/glucose_by_agerange.png')
plt.close()
report_content += "### Glucose Range by Age Group\n"
report_content += "![Glucose by Age Group](eda_images/glucose_by_agerange.png)\n\n"
report_content += "**Analysis:**\n"
report_content += df.groupby(['AgeRange', 'GlucoseRange']).size().unstack().to_markdown() + "\n\n"


# Cholesterol
def cholestrol_range(value):
    value = float(value)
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

df["CholestrolRange"] = df["Cholestrol"].apply(cholestrol_range)
# Cholesterol Violin Plots (Example: vs Disease)
plt.figure(figsize=(10,6))
sns.violinplot(data=df, y="CholestrolRange", x="Disease")
plt.title('Cholesterol Range vs Disease')
plt.savefig('eda_images/cholesterol_vs_disease.png')
plt.close()

report_content += "### Cholesterol Range vs Disease\n"
report_content += "![Cholesterol vs Disease](eda_images/cholesterol_vs_disease.png)\n\n"

# RBC
def rbc_range(value):
    value = float(value)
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

df["RBCRange"] = df["RBC"].apply(rbc_range)
plt.figure(figsize=(10,6))
sns.violinplot(data=df, y="RBCRange", x="Disease")
plt.title('RBC Range vs Disease')
plt.savefig('eda_images/rbc_vs_disease.png')
plt.close()

report_content += "### RBC Range vs Disease\n"
report_content += "![RBC vs Disease](eda_images/rbc_vs_disease.png)\n\n"

# WBC
def wbc_range(value):
    value = float(value)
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

df["WBCRange"] = df["WBC"].apply(wbc_range)
plt.figure(figsize=(10,6))
sns.violinplot(data=df, y="WBCRange", x="Disease")
plt.title('WBC Range vs Disease')
plt.savefig('eda_images/wbc_vs_disease.png')
plt.close()

report_content += "### WBC Range vs Disease\n"
report_content += "![WBC vs Disease](eda_images/wbc_vs_disease.png)\n\n"


# Write Report
with open("EDA_Report.md", "w") as f:
    f.write(report_content)

print("Report generated successfully as EDA_Report.md")
