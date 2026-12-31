from math import nan
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
# %matplotlib inline

df = pd.read_excel("Filtered_Diabetes_Heart_Hypertension.xlsx", sheet_name='Main_Dataset_Filtered')
# print(df.head())

print(df.columns)
df.dropna()

# print(df.shape)
# print(df['Allergies'].unique())
# Fills NaN values with the string 'None'
df['Allergies'] = df['Allergies'].fillna('No Allergy')

colors = sns.color_palette('pastel')

# for allergy in df['Allergies'].unique():
#     # sum += df[df['Allergies'] == allergy]['Allergies'].count()
#     allergy = df[df['Allergies'] == allergy]
#     # sns.countplot(allergy, x='Disease')
#     plt.title(allergy['Allergies'].iloc[0])
#     plt.pie(allergy['Disease'].value_counts(), labels=allergy['Disease'].unique(), autopct='%1.1f%%', colors=colors)
#     plt.show()

# sns.barplot(df['Allergies'], df['Disease'])
# plt.show()


# allAllergies = df[df['Allergies'] != 'No Allergy']
# sns.barplot(allAllergies['Allergies'], allAllergies['Disease'])
# plt.show()
# allerge and their lab values

# allAllergies = df[df['Allergies'] != 'No Allergy']
# sns.countplot(
#     x=allAllergies['Disease'],  # Use 'hue' for the colors
#     palette='viridis',
#     legend=True                 # Hide the redundant legend
# )
# plt.show()

# print(df.columns[3:14])
# plt.figure(figsize=(12,6))
# for labvalue in df.columns[3:14]:
#         sns.violinplot(
#     data=df,
#     x='Allergies',
#     y=labvalue,
#     palette='viridis',
#     )
#         plt.show()

# print(df['Diagnosis_Status'].unique())

# ageRangedf = df.copy()

# ageRangedf['AgeRange'] = pd.cut(
#     ageRangedf['Age'],
#     bins=[0, 18, 30, 45, 60, 200],
#     labels=['0-18', '19-30', '31-45', '46-60', '60+']
# )
# ageRangedf.groupby(['AgeRange', 'Diagnosis_Status']).size().unstack().plot(kind='bar', stacked=True)
# plt.show()

range_JSON = {
  "Diabetes": {
    "Glucose": [
      { "min": 70, "max": 99, "label": "Normal" },
      { "min": 100, "max": 125, "label": "Prediabetic" },
      { "min": 126, "max": 200, "label": "Diabetic" },
      { "min": 90, "max": 120, "label": "Post-Diabetic" }
    ],
    "Cholestrol": [
      { "min": 125, "max": 200, "label": "Normal" },
      { "min": 200, "max": 239, "label": "Prediabetic" },
      { "min": 240, "max": 300, "label": "Diabetic" },
      { "min": 150, "max": 200, "label": "Post-Diabetic" }
    ],
    "RBC": [
      { "min": 4.2, "max": 5.9, "label": "Normal" },
      { "min": 5.9, "max": 6.2, "label": "Prediabetic" },
      { "min": 6.2, "max": 7, "label": "Diabetic" },
      { "min": 4.5, "max": 6, "label": "Post-Diabetic" }
    ],
    "WBC": [
      { "min": 4500, "max": 11000, "label": "Normal" },
      { "min": 11000, "max": 13000, "label": "Prediabetic" },
      { "min": 13000, "max": 18000, "label": "Diabetic" },
      { "min": 5000, "max": 11500, "label": "Post-Diabetic" }
    ]
  },

  "Hypertension": {
    # "Blood Pressure Systolic": [
    #   { "min": 110, "max": 120, "label": "Normal" },
    #   { "min": 121, "max": 139, "label": "Pre-Hypertensive" },
    #   { "min": 140, "max": 180, "label": "Hypertensive" },
    #   { "min": 115, "max": 130, "label": "Post-Hypertensive" }
    # ],
    # "Blood Pressure Diastolic": [
    #   { "min": 70, "max": 80, "label": "Normal" },
    #   { "min": 81, "max": 89, "label": "Pre-Hypertensive" },
    #   { "min": 90, "max": 120, "label": "Hypertensive" },
    #   { "min": 75, "max": 85, "label": "Post-Hypertensive" }
    # ],
    "Cholestrol": [
      { "min": 125, "max": 200, "label": "Normal" },
      { "min": 200, "max": 220, "label": "Pre-Hypertensive" },
      { "min": 220, "max": 260, "label": "Hypertensive" },
      { "min": 150, "max": 200, "label": "Post-Hypertensive" }
    ],
    "RBC": [
      { "min": 4.2, "max": 5.9, "label": "Normal" },
      { "min": 5.9, "max": 6.3, "label": "Pre-Hypertensive" },
      { "min": 6.3, "max": 7.2, "label": "Hypertensive" },
      { "min": 4.5, "max": 6.1, "label": "Post-Hypertensive" }
    ],
    "WBC": [
      { "min": 4500, "max": 11000, "label": "Normal" },
      { "min": 11000, "max": 12500, "label": "Pre-Hypertensive" },
      { "min": 12500, "max": 17000, "label": "Hypertensive" },
      { "min": 5000, "max": 11500, "label": "Post-Hypertensive" }
    ]
  },

  "Heart Disease": {
    "Cholestrol": [
      { "min": 125, "max": 200, "label": "Normal" },
      { "min": 200, "max": 239, "label": "Pre-HeartDisease" },
      { "min": 240, "max": 300, "label": "HeartDisease" },
      { "min": 130, "max": 180, "label": "Post-Treatment" }
    ],
    # "Blood Pressure Systolic": [
    #   { "min": 110, "max": 120, "label": "Normal" },
    #   { "min": 121, "max": 139, "label": "Pre-HeartDisease" },
    #   { "min": 140, "max": 180, "label": "HeartDisease" },
    #   { "min": 115, "max": 130, "label": "Post-Treatment" }
    # ],
    # "Blood Pressure Diastolic": [
    #   { "min": 70, "max": 80, "label": "Normal" },
    #   { "min": 80, "max": 89, "label": "Pre-HeartDisease" },
    #   { "min": 90, "max": 120, "label": "HeartDisease" },
    #   { "min": 75, "max": 85, "label": "Post-Treatment" }
    # ],
    "RBC": [
      { "min": 4.2, "max": 5.9, "label": "Normal" },
      { "min": 5.8, "max": 6.2, "label": "Pre-HeartDisease" },
      { "min": 6.2, "max": 7, "label": "HeartDisease" },
      { "min": 4.5, "max": 6, "label": "Post-Treatment" }
    ],
    "WBC": [
      { "min": 4500, "max": 11000, "label": "Normal" },
      { "min": 11000, "max": 13000, "label": "Pre-HeartDisease" },
      { "min": 13000, "max": 18000, "label": "HeartDisease" },
      { "min": 5000, "max": 11500, "label": "Post-Treatment" }
    ]
  }
}

# def category(row):
#     for disease in range_JSON:
#         for labvalue in range_JSON[disease]:
#             if row[labvalue] < range_JSON[disease][labvalue][0]['min']:
#                 return range_JSON[disease][labvalue][0]['label']
#             elif row[labvalue] > range_JSON[disease][labvalue][len(range_JSON[disease][labvalue]) - 1]['max']:
#                 return range_JSON[disease][labvalue][len(range_JSON[disease][labvalue]) - 1]['label']
#             else:
#                 for i in range(len(range_JSON[disease][labvalue]) - 1):
#                     if row[labvalue] >= range_JSON[disease][labvalue][i]['min'] and row[labvalue] <= range_JSON[disease][labvalue][i + 1]['max']:
#                         return range_JSON[disease][labvalue][i + 1]['label']

# #create a logic to plot the ranges
# for disease in range_JSON:
#     for labvalue in range_JSON[disease]:
#         print(disease, labvalue)


# for disease in range_JSON:
#     for labvalue in range_JSON[disease]:
#         df["GlucoseRange"] = df["Glucose"].apply(glucose_range)
#         sns.violinplot(data=df, x="GlucoseRange", y="Age")
#         plt.show()

# def get_range(value, ranges):
#     print(value)
#     for r in ranges:
#         low = int(r["min"])
#         high = int(r["max"])
#         if pd.isna(value) and low <= value <= high:
#             return r["label"]
#     return "Out of Range"


# for disease, tests in range_JSON.items():
#     for test_name, ranges in tests.items():
#         print(disease, test_name)
#         if test_name in df.columns:
#             df[test_name] = df[test_name].apply(lambda x: get_range(x, ranges))
#             print(df[test_name])
#     # sns.boxplot(data=df, disease)
#     # plt.show()

# print(df.head())

# val = True
# def get_range(value, ranges):
#     # print(ranges)
#     for r in ranges:
#         low = int(r["min"])
#         high = int(r["max"])
#         if pd.isna(value) and low <= value <= high:
#             return r["label"]
#     return "Out of Range"


# for disease, tests in range_JSON.items():
#     for test_name, ranges in tests.items():
#         # print(test_name)
#         if test_name in df.columns:
#             print(test_name)
#             df[test_name] = df[test_name].apply(lambda x: get_range(x, ranges))
# print(df.head())

# sns.countplot(df['Cholestrol'])


# range_JSON = {
#   "Diabetes": {
#     "Glucose": [
#       { "min": 70, "max": 99, "label": "Normal" },
#       { "min": 100, "max": 125, "label": "Prediabetic" },
#       { "min": 126, "max": 200, "label": "Diabetic" },
#       { "min": 90, "max": 120, "label": "Post-Diabetic" }
#     ],
#     "Cholestrol": [
#       { "min": 125, "max": 200, "label": "Normal" },
#       { "min": 200, "max": 239, "label": "Prediabetic" },
#       { "min": 240, "max": 300, "label": "Diabetic" },
#       { "min": 150, "max": 200, "label": "Post-Diabetic" }
#     ],
#     "RBC": [
#       { "min": 4.2, "max": 5.9, "label": "Normal" },
#       { "min": 5.9, "max": 6.2, "label": "Prediabetic" },
#       { "min": 6.2, "max": 7, "label": "Diabetic" },
#       { "min": 4.5, "max": 6, "label": "Post-Diabetic" }
#     ],
#     "WBC": [
#       { "min": 4500, "max": 11000, "label": "Normal" },
#       { "min": 11000, "max": 13000, "label": "Prediabetic" },
#       { "min": 13000, "max": 18000, "label": "Diabetic" },
#       { "min": 5000, "max": 11500, "label": "Post-Diabetic" }
#     ]
#   },

#   "Hypertension": {
#     # "Blood Pressure Systolic": [
#     #   { "min": 110, "max": 120, "label": "Normal" },
#     #   { "min": 121, "max": 139, "label": "Pre-Hypertensive" },
#     #   { "min": 140, "max": 180, "label": "Hypertensive" },
#     #   { "min": 115, "max": 130, "label": "Post-Hypertensive" }
#     # ],
#     # "Blood Pressure Diastolic": [
#     #   { "min": 70, "max": 80, "label": "Normal" },
#     #   { "min": 81, "max": 89, "label": "Pre-Hypertensive" },
#     #   { "min": 90, "max": 120, "label": "Hypertensive" },
#     #   { "min": 75, "max": 85, "label": "Post-Hypertensive" }
#     # ],
#     "Cholestrol": [
#       { "min": 125, "max": 200, "label": "Normal" },
#       { "min": 200, "max": 220, "label": "Pre-Hypertensive" },
#       { "min": 220, "max": 260, "label": "Hypertensive" },
#       { "min": 150, "max": 200, "label": "Post-Hypertensive" }
#     ],
#     "RBC": [
#       { "min": 4.2, "max": 5.9, "label": "Normal" },
#       { "min": 5.9, "max": 6.3, "label": "Pre-Hypertensive" },
#       { "min": 6.3, "max": 7.2, "label": "Hypertensive" },
#       { "min": 4.5, "max": 6.1, "label": "Post-Hypertensive" }
#     ],
#     "WBC": [
#       { "min": 4500, "max": 11000, "label": "Normal" },
#       { "min": 11000, "max": 12500, "label": "Pre-Hypertensive" },
#       { "min": 12500, "max": 17000, "label": "Hypertensive" },
#       { "min": 5000, "max": 11500, "label": "Post-Hypertensive" }
#     ]
#   },

#   "Heart Disease": {
#     "Cholestrol": [
#       { "min": 125, "max": 200, "label": "Normal" },
#       { "min": 200, "max": 239, "label": "Pre-HeartDisease" },
#       { "min": 240, "max": 300, "label": "HeartDisease" },
#       { "min": 130, "max": 180, "label": "Post-Treatment" }
#     ],
#     # "Blood Pressure Systolic": [
#     #   { "min": 110, "max": 120, "label": "Normal" },
#     #   { "min": 121, "max": 139, "label": "Pre-HeartDisease" },
#     #   { "min": 140, "max": 180, "label": "HeartDisease" },
#     #   { "min": 115, "max": 130, "label": "Post-Treatment" }
#     # ],
#     # "Blood Pressure Diastolic": [
#     #   { "min": 70, "max": 80, "label": "Normal" },
#     #   { "min": 80, "max": 89, "label": "Pre-HeartDisease" },
#     #   { "min": 90, "max": 120, "label": "HeartDisease" },
#     #   { "min": 75, "max": 85, "label": "Post-Treatment" }
#     # ],
#     "RBC": [
#       { "min": 4.2, "max": 5.9, "label": "Normal" },
#       { "min": 5.8, "max": 6.2, "label": "Pre-HeartDisease" },
#       { "min": 6.2, "max": 7, "label": "HeartDisease" },
#       { "min": 4.5, "max": 6, "label": "Post-Treatment" }
#     ],
#     "WBC": [
#       { "min": 4500, "max": 11000, "label": "Normal" },
#       { "min": 11000, "max": 13000, "label": "Pre-HeartDisease" },
#       { "min": 13000, "max": 18000, "label": "HeartDisease" },
#       { "min": 5000, "max": 11500, "label": "Post-Treatment" }
#     ]
#   }
# }
# val = True
# def get_range(value, ranges):
#     for r in ranges:
#         low = int(r["min"])
#         high = int(r["max"])
#         if pd.isna(value) and low <= value <= high:
#             return r["label"]
#     return "Out of Range"


# for disease, tests in range_JSON.items():
#     for test_name, ranges in tests.items():
#         print(test_name)
#         if test_name in df.columns:
#             df[test_name] = df[test_name].apply(lambda x: get_range(x, ranges))
# print(df.head())

# sns.countplot(df['Cholestrol'])

# print(df['Smoking_Status'].unique())

range_JSON = {
  "Diabetes": {
    "Glucose": [
      { "min": 70, "max": 99, "label": "Normal" },
      { "min": 100, "max": 125, "label": "Prediabetic" },
      { "min": 126, "max": 200, "label": "Diabetic" },
      { "min": 90, "max": 120, "label": "Post-Diabetic" }
    ],
    "Cholestrol": [
      { "min": 125, "max": 200, "label": "Normal" },
      { "min": 200, "max": 239, "label": "Prediabetic" },
      { "min": 240, "max": 300, "label": "Diabetic" },
      { "min": 150, "max": 200, "label": "Post-Diabetic" }
    ],
    "RBC": [
      { "min": 4.2, "max": 5.9, "label": "Normal" },
      { "min": 5.9, "max": 6.2, "label": "Prediabetic" },
      { "min": 6.2, "max": 7, "label": "Diabetic" },
      { "min": 4.5, "max": 6, "label": "Post-Diabetic" }
    ],
    "WBC": [
      { "min": 4500, "max": 11000, "label": "Normal" },
      { "min": 11000, "max": 13000, "label": "Prediabetic" },
      { "min": 13000, "max": 18000, "label": "Diabetic" },
      { "min": 5000, "max": 11500, "label": "Post-Diabetic" }
    ]
  },

  "Hypertension": {
    "Cholestrol": [
      { "min": 125, "max": 200, "label": "Normal" },
      { "min": 200, "max": 220, "label": "Pre-Hypertensive" },
      { "min": 220, "max": 260, "label": "Hypertensive" },
      { "min": 150, "max": 200, "label": "Post-Hypertensive" }
    ],
    "RBC": [
      { "min": 4.2, "max": 5.9, "label": "Normal" },
      { "min": 5.9, "max": 6.3, "label": "Pre-Hypertensive" },
      { "min": 6.3, "max": 7.2, "label": "Hypertensive" },
      { "min": 4.5, "max": 6.1, "label": "Post-Hypertensive" }
    ],
    "WBC": [
      { "min": 4500, "max": 11000, "label": "Normal" },
      { "min": 11000, "max": 12500, "label": "Pre-Hypertensive" },
      { "min": 12500, "max": 17000, "label": "Hypertensive" },
      { "min": 5000, "max": 11500, "label": "Post-Hypertensive" }
    ]
  },

  "Heart Disease": {
    "Cholestrol": [
      { "min": 125, "max": 200, "label": "Normal" },
      { "min": 200, "max": 239, "label": "Pre-HeartDisease" },
      { "min": 240, "max": 300, "label": "HeartDisease" },
      { "min": 130, "max": 180, "label": "Post-Treatment" }
    ],
    # "Blood Pressure Systolic": [
    #   { "min": 110, "max": 120, "label": "Normal" },
    #   { "min": 121, "max": 139, "label": "Pre-HeartDisease" },
    #   { "min": 140, "max": 180, "label": "HeartDisease" },
    #   { "min": 115, "max": 130, "label": "Post-Treatment" }
    # ],
    # "Blood Pressure Diastolic": [
    #   { "min": 70, "max": 80, "label": "Normal" },
    #   { "min": 80, "max": 89, "label": "Pre-HeartDisease" },
    #   { "min": 90, "max": 120, "label": "HeartDisease" },
    #   { "min": 75, "max": 85, "label": "Post-Treatment" }
    # ],
    "RBC": [
      { "min": 4.2, "max": 5.9, "label": "Normal" },
      { "min": 5.8, "max": 6.2, "label": "Pre-HeartDisease" },
      { "min": 6.2, "max": 7, "label": "HeartDisease" },
      { "min": 4.5, "max": 6, "label": "Post-Treatment" }
    ],
    "WBC": [
      { "min": 4500, "max": 11000, "label": "Normal" },
      { "min": 11000, "max": 13000, "label": "Pre-HeartDisease" },
      { "min": 13000, "max": 18000, "label": "HeartDisease" },
      { "min": 5000, "max": 11500, "label": "Post-Treatment" }
    ]
  }
}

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
    df['Age'],
    bins=[0, 18, 30, 45, 60, 200],
    labels=['0-18', '19-30', '31-45', '46-60', '60+']
)

df.groupby(['AgeRange', 'GlucoseRange']).size().unstack().plot(kind='bar')
sns.violinplot(data=df, y="GlucoseRange", x="Disease")
sns.violinplot(data=df, y="GlucoseRange", x="Smoking_Status")
sns.violinplot(data=df, y="GlucoseRange", x="Alcohol_Use")

df.groupby(['Gender', 'GlucoseRange']).size().unstack().plot(kind='bar')

for ls in df['GlucoseRange'].unique():
    data = df[df['GlucoseRange'] == ls]
    plt.title(data['GlucoseRange'].iloc[0])
    plt.pie(data['Family_History'].value_counts(), labels=data['Family_History'].unique(), autopct='%1.1f%%', colors=colors)
    plt.show()

for ls in df['GlucoseRange'].unique():
    data = df[df['GlucoseRange'] == ls]
    plt.title(data['GlucoseRange'].iloc[0])
    plt.pie(data['Lifestyle_Notes'].value_counts(), labels=data['Lifestyle_Notes'].unique(), autopct='%1.1f%%', colors=colors)
    plt.show()


# plt.show()