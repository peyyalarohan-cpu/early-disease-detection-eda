import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_excel("reprocessed_dataset.xlsx")
# print(df.head())
print(df.columns)

df['Family History'] = df['Family History'].fillna('No Family History')
df['Alcohol Use'] = df['Alcohol Use'].fillna('No Alcohol Use')
df['Activity Level'] = df['Activity Level'].fillna('No Activity Level')
df['Allergies'] = df['Allergies'].fillna('No Allergies')


colors = sns.color_palette('Spectral')

for allergy in df['Disease'].unique():
    allergy = df[df['Disease'] == allergy]
    plt.title(allergy['Disease'].iloc[0])
    plt.pie(allergy['Allergies'].value_counts(), labels=allergy['Allergies'].unique(), colors=colors)
    plt.show()
