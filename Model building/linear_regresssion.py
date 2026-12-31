import pandas as pd
from sklearn.model_selection import train_test_split, GridSearchCV
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report

# Load data
df = pd.read_csv("realistic_early_disease.csv")

# Features & target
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

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

# Preprocessing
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

# Logistic Regression with GridSearch
log_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", LogisticRegression(
        solver="lbfgs",
        max_iter=4000,
        class_weight="balanced"
    ))
])

param_grid = {"classifier__C": [0.01, 0.05, 0.1, 0.5, 1.0, 2.0]}

grid = GridSearchCV(log_pipeline, param_grid, cv=5, scoring="f1_macro", n_jobs=-1)
grid.fit(X_train, y_train)

best_log_model = grid.best_estimator_
y_pred_log = best_log_model.predict(X_test)

print("=== Logistic Regression ===")
print("Best C:", grid.best_params_)
print("Accuracy:", accuracy_score(y_test, y_pred_log))
print(classification_report(y_test, y_pred_log))

# Random Forest
rf_pipeline = Pipeline([
    ("preprocessor", preprocessor),
    ("classifier", RandomForestClassifier(
        n_estimators=300,
        max_depth=15,
        min_samples_split=5,
        class_weight="balanced",
        random_state=42,
        n_jobs=-1
    ))
])

rf_pipeline.fit(X_train, y_train)
y_pred_rf = rf_pipeline.predict(X_test)

print("=== Random Forest ===")
print("Accuracy:", accuracy_score(y_test, y_pred_rf))
print(classification_report(y_test, y_pred_rf))