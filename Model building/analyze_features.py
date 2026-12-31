import pandas as pd

df = pd.read_csv("realistic_early_disease.csv")

print("--- Symptoms Analysis ---")
symptoms = df["Symptoms"].dropna().unique()
print(f"Unique Symptom Strings: {len(symptoms)}")
print("First 10 distinct values:")
for s in symptoms[:10]:
    print(f"  - {s}")

print("\n--- Allergies Analysis ---")
allergies = df["Allergies"].dropna().unique()
print(f"Unique Allergy Strings: {len(allergies)}")
print("First 10 distinct values:")
for a in allergies[:10]:
    print(f"  - {a}")
    
# Check Comorbidity Flags as well
if "Comorbidity Flags" in df.columns:
    print("\n--- Comorbidity Flags Analysis ---")
    flags = df["Comorbidity Flags"].dropna().unique()
    print("First 10 distinct values:")
    for f in flags[:10]:
        print(f"  - {f}")
