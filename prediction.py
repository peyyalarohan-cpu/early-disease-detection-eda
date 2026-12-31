import streamlit as st
import pandas as pd
import joblib

from workflow import MODEL_FILE

st.set_page_config(page_title="Early Disease Detection", layout="wide")
st.title("Early Disease Detection")
st.caption("Educational model demonstration. Do not use it for diagnosis or treatment decisions.")


@st.cache_resource
def load_models(modified_at):
    # Only load the local artifact created by workflow.py.
    return joblib.load(MODEL_FILE)


if not MODEL_FILE.is_file():
    st.info("Train the included models first with: python workflow.py train")
    st.stop()

bundle = load_models(MODEL_FILE.stat().st_mtime_ns)
model_name = st.selectbox("Model", list(bundle["models"]))


def is_valid_select(value):
    return value is not None

def is_valid_number(value):
    return value is not None and value > 0

with st.form("health_form"):

    errors = []

    st.subheader("Demographics")
    col1, col2, col3 = st.columns(3)

    with col1:
        gender = st.selectbox("Gender *", ["Male", "Female"], index=None, placeholder="Select Gender")
        if not is_valid_select(gender):
            errors.append("Gender is required")

        profession = st.selectbox("Profession *", ['Retired','White-Collar','Blue-Collar'], index=None)
        if not is_valid_select(profession):
            errors.append("Profession is required")

    with col2:
        age = st.number_input("Age *", min_value=0, step=1, placeholder="Enter Age")
        if not is_valid_number(age):
            errors.append("Age must be greater than 0")
        
        geographical_location = st.selectbox("Geographical Location *", ['Town','Metro City','Rural / Village'], index=None)
        if not is_valid_select(geographical_location):
            errors.append("Geographical Location is required")

    with col3:
        bmi = st.selectbox("BMI category *", ["Underweight", "Normal", "Overweight", "Obese"], index=None)
        if not is_valid_select(bmi):
            errors.append("BMI category is required")

        activity_level = st.selectbox("Activity Level *", ["Low", "Moderate", "Active"], index=None, placeholder="Select Activity Level")
        if not is_valid_select(activity_level):
            errors.append("Activity Level is required")

    st.subheader("Laboratory Tests")
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        hemoglobin = st.number_input("Hemoglobin *", min_value=0.0, value=None, placeholder="Enter Hemoglobin")
        rbc = st.number_input("RBC *", min_value=0.0, value=None, placeholder="Enter RBC")
        wbc = st.number_input("WBC *", min_value=0.0, value=None, placeholder="Enter WBC")

    with col2:
        ast = st.number_input("AST *", min_value=0.0, value=None, placeholder="Enter AST")
        alt = st.number_input("ALT *", min_value=0.0, value=None, placeholder="Enter ALT")
        cholesterol = st.number_input("Cholesterol *", min_value=0.0, value=None, placeholder="Enter Cholesterol")

    with col3:
        creatinine = st.number_input("Creatinine *", min_value=0.0, value=None, placeholder="Enter Creatinine")
        glucose = st.number_input("Glucose *", min_value=0.0, value=None, placeholder="Enter Glucose")
        lipase = st.number_input("Lipase *", min_value=0.0, value=None, placeholder="Enter Lipase")

    with col4:
        spirometry = st.number_input("Spirometry (%) *", min_value=0.0, max_value=100.0, value=None, placeholder="0 - 100")
        troponin = st.number_input("Troponin *", min_value=0.0, value=None, placeholder="Enter Troponin")

    numeric_fields = {
        "Hemoglobin": hemoglobin, "RBC": rbc, "WBC": wbc,
        "AST": ast, "ALT": alt, "Cholesterol": cholesterol,
        "Creatinine": creatinine, "Glucose": glucose, "Lipase": lipase,
        "Spirometry": spirometry, "Troponin": troponin
    }

    for name, value in numeric_fields.items():
        if not is_valid_number(value):
            errors.append(f"{name} must be greater than 0")

    st.subheader("Lifestyle & Medical History")
    col1, col2, col3 = st.columns(3)

    with col1:
        smoking_status = st.selectbox("Smoking Status *", ["Non-smoker", "Current smoker", "Former smoker"], index=None)
        if not is_valid_select(smoking_status):
            errors.append("Smoking Status is required")

    with col2:
        alcohol_use = st.selectbox("Alcohol Use *", ["No-Use", "Light", "Moderate", "Heavy"], index=None)
        if not is_valid_select(alcohol_use):
            errors.append("Alcohol Use is required")

    with col3:
        family_history = st.selectbox("Family History *", ["Hypertension", "Normal", "Obesity", "Diabetes", "Thyroid problem", "Heart Disease"], index=None)
        if not is_valid_select(family_history):
            errors.append("Family History is required")

    st.subheader("Symptoms & Allergies")

    symptoms = st.selectbox(
        "Symptoms *",
        [
            "No symptoms","Nighttime coughing","Increased thirst","Occasional fatigue",
            "Thirst, frequent urination","Shortness of breath","Shortness of breath at rest",
            "Fatigue, blurred vision","Fatigue, swelling","Headaches, dizziness",
            "Frequent urination","Occasional headache","Fatigue","Chest tightness",
            "Chronic cough","Mild fatigue"
        ],
        index=None
    )
    if not is_valid_select(symptoms):
        errors.append("Symptoms are required")

    allergies = st.selectbox("Allergies *", ["No-Allergy", "Dust", "Mold", "Pollen", "Nuts"], index=None)
    if not is_valid_select(allergies):
        errors.append("Allergies are required")

    submitted = st.form_submit_button("Submit")

if submitted and errors:
    st.error("Please fill all the fields")
    # for err in set(errors):
    #     st.write(f"• {err}")

if submitted and not errors:
    input_df = pd.DataFrame([{
        "Gender": gender,
        "Age": age,
        "Profession": profession,
        "BMI": bmi,
        "Geographic Location Exposure": geographical_location,
        "Hemoglobin": hemoglobin,
        "RBC": rbc,
        "WBC": wbc,
        "AST": ast,
        "ALT": alt,
        "Cholesterol": cholesterol,
        "Creatinine": creatinine,
        "Glucose": glucose,
        "Lipase": lipase,
        "Spirometry (%)": spirometry,
        "Troponin": troponin,
        "Smoking Status": smoking_status,
        "Alcohol Use": alcohol_use,
        "Activity Level": activity_level,
        "Family History": family_history,
        "Symptoms": symptoms,
        "Allergies": allergies
    }])

    st.success("Form submitted successfully")
    st.subheader("Input Data")
    st.dataframe(input_df)

    model_input = input_df.loc[:, bundle["features"]].copy()
    missing_categories = {
        "Alcohol Use": "No-Use",
        "Family History": "Normal",
        "Allergies": "No-Allergy",
    }
    for column, label in missing_categories.items():
        values = model_input[column]
        model_input[column] = values.mask(values.eq(label))
    prediction = bundle["models"][model_name].predict(model_input)[0]
    st.subheader("Prediction Result")
    st.write(prediction)
