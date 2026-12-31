import pandas as pd

df = pd.read_csv("realistic_early_disease.csv")
print(df.columns)

# print(df['Symptoms'].unique())
# print(df['Family History'].unique())
# print(df['Smoking Status'].unique())
# print(df['Alcohol Use'].unique())
# print(df['Activity Level'].unique())
# print(df['Allergies'].unique())

print(df['Profession'].unique())
print(df['Geographic Location Exposure'].unique())
