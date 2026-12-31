import pandas as pd
import os
from docx import Document
from docx.shared import Inches, Pt
from docx.enum.text import WD_ALIGN_PARAGRAPH

# Load Data
try:
    df = pd.read_excel("Filtered_Diabetes_Heart_Hypertension.xlsx", sheet_name='Main_Dataset_Filtered')
except FileNotFoundError:
    print("Error: 'Filtered_Diabetes_Heart_Hypertension.xlsx' not found. Please ensure the file exists.")
    exit()

# Data Cleaning (Same as before to match logic)
df['Allergies'] = df['Allergies'].fillna('No Allergy')

# Helper to create table from dataframe
def add_df_to_table(doc, data, index_name=None):
    # Retrieve index and columns
    if index_name:
        data = data.reset_index().rename(columns={'index': index_name})
    else:
        data = data.reset_index()
    
    # Create table
    table = doc.add_table(rows=1, cols=len(data.columns))
    table.style = 'Table Grid'
    
    # Header
    hdr_cells = table.rows[0].cells
    for i, col_name in enumerate(data.columns):
        run = hdr_cells[i].paragraphs[0].add_run(str(col_name))
        run.bold = True
    
    # Rows
    for _, row in data.iterrows():
        row_cells = table.add_row().cells
        for i, val in enumerate(row):
            # Format floats
            if isinstance(val, float):
                row_cells[i].text = f"{val:.2f}"
            else:
                row_cells[i].text = str(val)
    doc.add_paragraph() # Spacer

# Initialize Document
doc = Document()
doc.add_heading('Detailed EDA Report', 0)

# --- Dataset Overview ---
doc.add_heading('Dataset Overview', level=1)
p = doc.add_paragraph()
p.add_run(f"Shape: {df.shape}\n").bold = True
p.add_run(f"Columns: {', '.join(df.columns)}")

# --- Allergies Analysis ---
doc.add_heading('Allergies Analysis', level=1)

# Individual Allergies
try:
    # We iterate based on the order we created images to map them correctly if possible, 
    # but using the unique values is safer.
    # Note: earlier script used `enumerate(df['Allergies'].unique())` for filenames
    unique_allergies = df['Allergies'].unique()
    
    for i, allergy in enumerate(unique_allergies):
        doc.add_heading(f'Disease Distribution for {allergy}', level=2)
        
        # Image
        img_path = f'eda_images/allergy_pie_{i}.png'
        if os.path.exists(img_path):
            doc.add_picture(img_path, width=Inches(4))
        
        # Analysis
        doc.add_heading('Analysis:', level=3)
        allergy_df = df[df['Allergies'] == allergy]
        counts = allergy_df['Disease'].value_counts()
        total = counts.sum()
        
        # Create a small summary dataframe for the table
        summary_data = pd.DataFrame({'Count': counts, 'Percentage': (counts / total * 100).map('{:.1f}%'.format)})
        add_df_to_table(doc, summary_data, index_name='Disease')

    # Overall Allergies
    doc.add_heading('Overall Allergies Distribution', level=2)
    if os.path.exists('eda_images/allergies_count.png'):
        doc.add_picture('eda_images/allergies_count.png', width=Inches(6))
    
    doc.add_heading('Analysis:', level=3)
    counts = df['Allergies'].value_counts()
    add_df_to_table(doc, pd.DataFrame({'Count': counts}), index_name='Allergy')

    # Disease with Allergies
    doc.add_heading('Diseases in Patients with Allergies', level=2)
    if os.path.exists('eda_images/disease_with_allergies.png'):
        doc.add_picture('eda_images/disease_with_allergies.png', width=Inches(5))
    
    doc.add_heading('Analysis:', level=3)
    allAllergies = df[df['Allergies'] != 'No Allergy']
    add_df_to_table(doc, pd.DataFrame({'Count': allAllergies['Disease'].value_counts()}), index_name='Disease')

    # Disease with No Allergies
    doc.add_heading('Diseases in Patients with No Allergies', level=2)
    if os.path.exists('eda_images/disease_no_allergies.png'):
        doc.add_picture('eda_images/disease_no_allergies.png', width=Inches(5))
    
    doc.add_heading('Analysis:', level=3)
    noAllergies = df[df['Allergies'] == 'No Allergy']
    add_df_to_table(doc, pd.DataFrame({'Count': noAllergies['Disease'].value_counts()}), index_name='Disease')
    
    # Lab values
    doc.add_heading('Lab Values Distribution by Allergies', level=2)
    lab_cols = df.columns[3:14]
    for i, labvalue in enumerate(lab_cols):
        doc.add_heading(f'{labvalue} vs Allergies', level=3)
        img_path = f'eda_images/lab_val_allergy_{i}.png'
        if os.path.exists(img_path):
            doc.add_picture(img_path, width=Inches(5))
        
        doc.add_paragraph('Analysis (Mean, Median, Std):')
        stats = df.groupby('Allergies')[labvalue].describe()[['mean', '50%', 'std']]
        add_df_to_table(doc, stats, index_name='Allergy')

except Exception as e:
    print(f"An error occurred during Allergies Analysis processing: {e}")

# --- Age Analysis ---
doc.add_heading('Age Analysis', level=1)
ageRangedf = df.copy()
ageRangedf['AgeRange'] = pd.cut(
    ageRangedf['Age'],
    bins=[0, 18, 30, 45, 60, 200],
    labels=['0-18', '19-30', '31-45', '46-60', '60+']
)

# Diagnosis by Age
doc.add_heading('Diagnosis Status by Age Range', level=2)
if os.path.exists('eda_images/diagnosis_by_age.png'):
    doc.add_picture('eda_images/diagnosis_by_age.png', width=Inches(6))

doc.add_heading('Analysis:', level=3)
counts = ageRangedf.groupby(['AgeRange', 'Diagnosis_Status'], observed=False).size().unstack()
add_df_to_table(doc, counts, index_name='Age Range')

# Allergies by Age
doc.add_heading('Allergies by Age Range', level=2)
if os.path.exists('eda_images/allergies_by_age.png'):
    doc.add_picture('eda_images/allergies_by_age.png', width=Inches(6))

doc.add_heading('Analysis:', level=3)
counts = ageRangedf.groupby(['AgeRange', 'Allergies'], observed=False).size().unstack()
add_df_to_table(doc, counts, index_name='Age Range')


# --- Diabetes Health Metrics Analysis ---
doc.add_heading('Diabetes Health Metrics Analysis', level=1)

# Glucose Prep
def glucose_range(value):
    try:
        value = int(value)
    except:
        return 'Out of Range'
    if 70 <= value <= 99:
        return "Normal"
    elif 100 <= value <= 125:
        return "Prediabetic"
    elif 126 <= value <= 200:
        return "Diabetic"
    else:
        return "Out of Range"

df["GlucoseRange"] = df["Glucose"].apply(glucose_range)

# Glucose Images
factors = ['Age', 'Disease', 'Smoking_Status', 'Alcohol_Use']
for factor in factors:
    doc.add_heading(f'Glucose Range vs {factor}', level=2)
    img_path = f'eda_images/glucose_vs_{factor}.png'
    if os.path.exists(img_path):
        doc.add_picture(img_path, width=Inches(5))

# Glucose by Age Range Table
doc.add_heading('Glucose Range by Age Group', level=2)
if os.path.exists('eda_images/glucose_by_agerange.png'):
    doc.add_picture('eda_images/glucose_by_agerange.png', width=Inches(6))

doc.add_heading('Analysis:', level=3)
df['AgeRange'] = pd.cut(df['Age'], bins=[0, 18, 30, 45, 60, 200], labels=['0-18', '19-30', '31-45', '46-60', '60+'])
counts = df.groupby(['AgeRange', 'GlucoseRange'], observed=False).size().unstack()
add_df_to_table(doc, counts, index_name='Age Range')

# Other metrics images
metrics = [
    ('Cholesterol', 'cholesterol_vs_disease.png'),
    ('RBC', 'rbc_vs_disease.png'),
    ('WBC', 'wbc_vs_disease.png')
]

for metric, img_file in metrics:
    doc.add_heading(f'{metric} Range vs Disease', level=2)
    img_path = f'eda_images/{img_file}'
    if os.path.exists(img_path):
        doc.add_picture(img_path, width=Inches(5))


doc.save('EDA_Report.docx')
print("Word document generated successfully: EDA_Report.docx")
