import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix
from sklearn.ensemble import RandomForestClassifier
import seaborn as sns
import matplotlib.pyplot as plt

# -------------------------------
# Load data
# -------------------------------
df = pd.read_csv("realistic_early_disease.csv")

features = [
    "Gender", "Age", "Profession", "BMI",
    "Geographic Location Exposure",
    "Hemoglobin", "RBC", "WBC", "AST", "ALT",
    "Cholesterol", "Spirometry (%)", "Creatinine",
    "Glucose", "Lipase", "Troponin",
    "Symptoms", "Family History",
    "Smoking Status", "Alcohol Use",
    "Activity Level", "Allergies"
]

target = "Disease"

categorical_features = [
    "Gender", "Profession", "BMI",
    "Geographic Location Exposure",
    "Symptoms", "Family History",
    "Smoking Status", "Alcohol Use",
    "Activity Level", "Allergies"
]

numerical_features = [
    "Age", "Hemoglobin", "RBC", "WBC",
    "AST", "ALT", "Cholesterol",
    "Spirometry (%)", "Creatinine",
    "Glucose", "Lipase", "Troponin"
]

X = df[features]
y = df[target]

# -------------------------------
# Train-test split
# -------------------------------
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# -------------------------------
# Preprocessing
# -------------------------------
numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler())
])

categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

preprocessor = ColumnTransformer([
    ("num", numeric_transformer, numerical_features),
    ("cat", categorical_transformer, categorical_features)
])

# -------------------------------
# Random Forest pipeline
# -------------------------------
rf_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        class_weight="balanced",  # handle imbalanced classes
        random_state=42,
        n_jobs=-1
    ))
])

# -------------------------------
# Hyperparameter tuning
# -------------------------------
param_grid = {
    "classifier__n_estimators": [300, 500],
    "classifier__max_depth": [10, 15, 20],
    "classifier__min_samples_split": [2, 5, 10],
    "classifier__max_features": ["sqrt", "log2"]
}

grid_rf = GridSearchCV(
    rf_pipeline, param_grid, cv=5, scoring="f1_macro", n_jobs=-1
)
grid_rf.fit(X_train, y_train)

# -------------------------------
# Evaluate
# -------------------------------
best_rf = grid_rf.best_estimator_
y_pred = best_rf.predict(X_test)

print("Best Params:", grid_rf.best_params_)
print("Accuracy:", accuracy_score(y_test, y_pred))
print(classification_report(y_test, y_pred))

# Confusion matrix
cm = confusion_matrix(y_test, y_pred, labels=y.unique())
plt.figure(figsize=(10,7))
sns.heatmap(cm, annot=True, fmt='d', xticklabels=y.unique(), yticklabels=y.unique(), cmap="Blues")
plt.ylabel("Actual")
plt.xlabel("Predicted")
plt.title("Confusion Matrix")
plt.show()
