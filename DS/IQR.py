import pandas as pd

df = pd.read_csv("Enhanced_Lab_test_dataset.csv")

df = df[['Gender', 'Age', 'Hemoglobin', 'RBC', 'WBC', 'AST', 'ALT',
       'Cholestrol', 'Spirometry', 'Creatinine', 'Glucose', 'Lipase',
       'Troponin', 'Disease',]]

def remove_outliers_iqr(data, columns):
    for col in columns:
        Q1 = data[col].quantile(0.25)
        Q3 = data[col].quantile(0.75)
        IQR = Q3 - Q1

        lower = Q1 - 1.5 * IQR
        upper = Q3 + 1.5 * IQR

        data = data[(data[col] >= lower) & (data[col] <= upper)]
    return data

numeric_cols = ['Hemoglobin', 'RBC', 'WBC', 'AST', 'ALT',
       'Cholestrol', 'Spirometry', 'Creatinine', 'Glucose', 'Lipase',
       'Troponin']

clean_df = remove_outliers_iqr(df, numeric_cols)

clean_df.to_csv("Filtered_data_IQR.csv", index=False)
