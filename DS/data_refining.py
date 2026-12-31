import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("Enhanced_Lab_test_dataset.csv")
# print(df)

# print(df.columns)

formated_df = df[['Gender', 'Age', 'Hemoglobin', 'RBC', 'WBC', 'AST', 'ALT',
       'Cholestrol', 'Spirometry', 'Creatinine', 'Glucose', 'Lipase',
       'Troponin', 'Disease']]

print(len(formated_df))

formated_df = formated_df.dropna()
print(len(formated_df))

# fig = plt.figure()

# plt.plot(formated_df['Age'], formated_df['Hemoglobin'])
# sns.displot(formated_df['Age'])

sns.jointplot(data=formated_df, x='Disease', y='RBC')
sns.jointplot(data=formated_df, x='Age', y='RBC', kind='reg')
sns.jointplot(data=formated_df, x='Age', y='WBC', kind='reg')
sns.jointplot(data=formated_df, x='Age', y='AST', kind='reg')
sns.jointplot(data=formated_df, x='Age', y='ALT')
sns.jointplot(data=formated_df, x='Age', y='Cholestrol')
sns.jointplot(data=formated_df, x='Age', y='Spirometry')
sns.jointplot(data=formated_df, x='Age', y='Creatinine')
sns.jointplot(data=formated_df, x='Age', y='Glucose')
sns.jointplot(data=formated_df, x='Age', y='Lipase')
sns.jointplot(data=formated_df, x='Age', y='Troponin', )


# sns.boxplot(data=formated_df, x='Age', y='Hemoglobin')

# formated_df[(formated_df['Disease'] == 'Asthma') & (formated_df['Lipase'] > 160)].count()
# plt.show()


# Disease types 
# 'Anemia', 'Asthma', 'Infection', 'Liver Disease',
# 'Cardiovascular disease', 'Diabetics', 'Kidney Disease',
# 'Heart attack', 'Pancreatitis'

# sns.jointplot(data=formated_df, x='Disease', y='Troponin', height=20)
# plt.show()

#Lipase
#High lipase level is associated with Pancreatics, Kidney, Heart ,Liver diseases, Anemia
#Hence asthma and Infection are not associated with high lipase level
# print(len(formated_df))
# formated_df = formated_df[
#     ~(
#         formated_df['Disease'].isin(['Asthma', 'Infection']) &
#         (formated_df['Lipase'] > 160)
#     )
# ]
# print(len(formated_df))

#Hemoglobin
#Lung diseases, Heart disease, Infection, Kidney disease, Liver disease
#Based on the research the hemoglobin level cannot be more than 25-27 g/dL any value beyond that should be removed
#The minimum limit cannot be below 1g/dL any value beyond that should be removed

# formated_df = formated_df[
#     (formated_df['Hemoglobin'] >= 1) & (formated_df['Hemoglobin'] <= 27)
# ]
# print(len(formated_df))


# # Max Limit is 11 and Min Limit is 0.5
# formated_df = formated_df[
#     (formated_df['RBC'] >= 0.5) & (formated_df['RBC'] <= 11)
# ]
# print(len(formated_df))

# sns.jointplot(data=formated_df, x='Disease', y='AST', height=20)
# sns.boxplot(data=formated_df, x='Disease', y='Spirometry')
# plt.show()

# limits = {
#     'Hemoglobin': (1, 27),
#     'RBC':        (0.5, 11),
#     'WBC':        (50, 20000),
#     'AST':        (1, 12000),
#     'ALT':        (1, 8000),
#     'Cholestrol': (30, 1200),
#     'Spirometry': (0.1, 7.5),
#     'Creatinine': (0.1, 20),
#     'Glucose':    (10, 1800),
#     'Lipase':     (1, 50000),
#     'Troponin':   (0.001, 100000)
    # 'WBC':        (1000, 100000),
    # 'AST':        (5, 10000),
    # 'ALT':        (5, 4000),
    # 'Cholestrol': (50, 1000),
    # 'Spirometry': (0.3, 7),
    # 'Creatinine': (0.2, 30),
    # 'Glucose':    (20, 2000),
    # 'Lipase':     (5, 10000),
    # 'Troponin':   (0.01, 57000)
# }

# for key, value in limits.items():
#     print(key, value)
#     formated_df = formated_df[(formated_df[key] >= value[0]) & (formated_df[key] <= value[1])]
#     print(len(formated_df))
# print(len(formated_df))


# print(formated_df['Age'].min())
# print(formated_df['Age'].max())

limits_common = {
    'WBC':        (1000, 400000),
    'AST':        (1, 12000),
    'ALT':        (1, 12000),
    'Cholestrol': (30, 1200),
    'Spirometry': (0.3, 7.5),
    'Creatinine': (0.1, 20),
    'Glucose':    (10, 1800),
    'Lipase':     (1, 50000),
    'Troponin':   (0.001, 150000)
}

limits_male = {
    'Hemoglobin': (5, 25),
    'RBC':        (2.0, 8.5)
}

limits_female = {
    'Hemoglobin': (4, 22),
    'RBC':        (1.8, 8.0)
}

def get_limits_for_row(row):
    if row['Gender'].lower() == 'male':
        return {**limits_common, **limits_male}
    else:
        return {**limits_common, **limits_female}

def is_valid(row):
    limits = get_limits_for_row(row)
    for col, (min_v, max_v) in limits.items():
        # if pd.isna(row[col]):
        #     return False
        if not (min_v <= row[col] <= max_v):
            return False
    return True

filtered_df = formated_df[formated_df.apply(is_valid, axis=1)]
print(len(filtered_df))

filtered_df.to_csv("Filtered_data.csv", index=False)

columns = filtered_df.columns[1:-1]
print(columns)

# for col in columns:
#     sns.jointplot(filtered_df, x='Disease', y=col)
#     plt.show()

diseases = filtered_df['Disease'].unique()
print(diseases)

for disease in diseases:
    print(filtered_df['Disease'].value_counts()[disease])

sns.countplot(filtered_df, x='Disease', palette='viridis')
plt.show()

# filtered_df['Age'].plot.kde()
# plt.show()