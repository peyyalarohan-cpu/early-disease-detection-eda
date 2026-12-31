from math import nan
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# Matplotlib figures are displayed or saved by the caller.

df = pd.read_excel("Filtered_Diabetes_Heart_Hypertension.xlsx", sheet_name='Main_Dataset_Filtered')
# print(df.head())

# print(df.columns)
df.dropna()

# print(df.shape)
# print(df['Allergies'].unique())
# Fills NaN values with the string 'None'
df['Allergies'] = df['Allergies'].fillna('No Allergy')

colors = sns.color_palette('pastel')

for allergy in df['Allergies'].unique():
    # sum += df[df['Allergies'] == allergy]['Allergies'].count()
    allergy = df[df['Allergies'] == allergy]
    # sns.countplot(allergy, x='Disease')
    plt.title(allergy['Allergies'].iloc[0])
    plt.pie(allergy['Disease'].value_counts(), labels=allergy['Disease'].unique(), autopct='%1.1f%%', colors=colors)
    plt.show()


# allerge and their lab values

#####################################\
#This plot defines people with allergies are prone to diseases
sns.countplot(df['Allergies'])
plt.show()

#What kind of diseases people are prone to in cases of allergies
allAllergies = df[df['Allergies'] != 'No Allergy']
sns.countplot(x=allAllergies['Disease'])
plt.show()

#What kind of diseases people are prone to in cases of allergies
allAllergies = df[df['Allergies'] == 'No Allergy']
sns.countplot(x=allAllergies['Disease'])
plt.show()

plt.figure(figsize=(12,6))
for labvalue in df.columns[3:14]:
        sns.catplot(data=df, x='Allergies', y=labvalue, height=6,aspect=1.7)
        plt.show()

plt.figure(figsize=(12,6))
normal_diagnosis_state = df[df['Diagnosis_Status'] == 'Normal']
for labvalue in df.columns[3:14]:
        sns.catplot(data=normal_diagnosis_state, x='Allergies', y=labvalue, height=6,aspect=1.7)
        plt.show()


plt.figure(figsize=(12,6))
normal_diagnosis_state = df[df['Diagnosis_Status'] != 'Normal']
for labvalue in df.columns[3:14]:
        sns.catplot(data=normal_diagnosis_state, x='Allergies', y=labvalue, height=6,aspect=1.7)
        plt.show()

ageRangedf = df.copy()

ageRangedf['AgeRange'] = pd.cut(
    ageRangedf['Age'],
    bins=[0, 18, 30, 45, 60, 200],
    labels=['0-18', '19-30', '31-45', '46-60', '60+']
)
ageRangedf.groupby(['AgeRange', 'Diagnosis_Status']).size().unstack().plot(kind='bar')
plt.show()

ageRangedf = df.copy()

ageRangedf['AgeRange'] = pd.cut(
    ageRangedf['Age'],
    bins=[0, 18, 30, 45, 60, 200],
    labels=['0-18', '19-30', '31-45', '46-60', '60+']
)
ageRangedf.groupby(['AgeRange', 'Allergies']).size().unstack().plot(kind='bar')
plt.show()

##Group by Glucose range
def glucose_range(value):
    # if 90 <= value <= 120:
    #     return "Post-Diabetic"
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
sns.violinplot(data=df, y="GlucoseRange", x="Age")

df['AgeRange'] = pd.cut(
    ageRangedf['Age'],
    bins=[0, 18, 30, 45, 60, 200],
    labels=['0-18', '19-30', '31-45', '46-60', '60+']
)

df.groupby(['AgeRange', 'GlucoseRange']).size().unstack().plot(kind='bar')
plt.show()

sns.violinplot(data=df, y="GlucoseRange", x="Disease")
plt.show()

sns.violinplot(data=df, y="GlucoseRange", x="Smoking_Status")
plt.show()

sns.violinplot(data=df, y="GlucoseRange", x="Alcohol_Use")
plt.show()

df.groupby(['Gender', 'GlucoseRange']).size().unstack().plot(kind='bar')
plt.show()

for ls in df['GlucoseRange'].unique():
    data = df[df['GlucoseRange'] == ls]
    plt.title(data['GlucoseRange'].iloc[0])
    plt.pie(data['Family_History'].value_counts(),
            labels=data['Family_History'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()

for ls in df['GlucoseRange'].unique():
    data = df[df['GlucoseRange'] == ls]
    plt.title(data['GlucoseRange'].iloc[0])
    plt.pie(data['Lifestyle_Notes'].value_counts(),
            labels=data['Lifestyle_Notes'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()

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
sns.violinplot(data=df, y="CholestrolRange", x="Disease")
plt.show()
sns.violinplot(data=df, y="CholestrolRange", x="Age")
plt.show()

df.groupby(['AgeRange', 'CholestrolRange']).size().unstack().plot(kind='bar')
plt.show()

sns.violinplot(data=df, y="CholestrolRange", x="Disease")
plt.show()

sns.violinplot(data=df, y="CholestrolRange", x="Smoking_Status")
plt.show()

sns.violinplot(data=df, y="CholestrolRange", x="Alcohol_Use")
plt.show()

df.groupby(['Gender', 'CholestrolRange']).size().unstack().plot(kind='bar')
plt.show()

for ls in df['CholestrolRange'].unique():
    data = df[df['CholestrolRange'] == ls]
    plt.title(data['CholestrolRange'].iloc[0])
    plt.pie(data['Family_History'].value_counts(),
            labels=data['Family_History'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()

for ls in df['CholestrolRange'].unique():
    data = df[df['CholestrolRange'] == ls]
    plt.title(data['CholestrolRange'].iloc[0])
    plt.pie(data['Lifestyle_Notes'].value_counts(),
            labels=data['Lifestyle_Notes'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()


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
sns.violinplot(data=df, y="RBCRange", x="Age")
plt.show()

df.groupby(['AgeRange', 'RBCRange']).size().unstack().plot(kind='bar')
plt.show()

sns.violinplot(data=df, y="RBCRange", x="Disease")
plt.show()

sns.violinplot(data=df, y="RBCRange", x="Smoking_Status")
plt.show()

sns.violinplot(data=df, y="RBCRange", x="Alcohol_Use")
plt.show()

df.groupby(['Gender', 'RBCRange']).size().unstack().plot(kind='bar')
plt.show()

for ls in df['RBCRange'].unique():
    data = df[df['RBCRange'] == ls]
    plt.title(data['RBCRange'].iloc[0])
    plt.pie(data['Family_History'].value_counts(),
            labels=data['Family_History'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()

for ls in df['RBCRange'].unique():
    data = df[df['RBCRange'] == ls]
    plt.title(data['RBCRange'].iloc[0])
    plt.pie(data['Lifestyle_Notes'].value_counts(),
            labels=data['Lifestyle_Notes'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()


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
sns.violinplot(data=df, y="WBCRange", x="Age")
plt.show()

df.groupby(['AgeRange', 'WBCRange']).size().unstack().plot(kind='bar')
plt.show()

sns.violinplot(data=df, y="WBCRange", x="Disease")
plt.show()

sns.violinplot(data=df, y="WBCRange", x="Smoking_Status")
plt.show()

sns.violinplot(data=df, y="WBCRange", x="Alcohol_Use")
plt.show()

df.groupby(['Gender', 'WBCRange']).size().unstack().plot(kind='bar')
plt.show()

for ls in df['WBCRange'].unique():
    data = df[df['WBCRange'] == ls]
    plt.title(data['WBCRange'].iloc[0])
    plt.pie(data['Family_History'].value_counts(),
            labels=data['Family_History'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()

for ls in df['WBCRange'].unique():
    data = df[df['WBCRange'] == ls]
    plt.title(data['WBCRange'].iloc[0])
    plt.pie(data['Lifestyle_Notes'].value_counts(),
            labels=data['Lifestyle_Notes'].unique(),
            autopct='%1.1f%%', colors=colors)
    plt.show()