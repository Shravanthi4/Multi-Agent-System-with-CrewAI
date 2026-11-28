import warnings
from pathlib import Path
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import joblib
from sklearn.model_selection import train_test_split, cross_val_score, learning_curve, RandomizedSearchCV
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler, OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier, export_text, plot_tree
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, roc_auc_score


ROOT = Path(__file__).parent
DATA = ROOT / "data"
MODELS = ROOT / "models"
DOCS = ROOT / "docs"
MODELS.mkdir(exist_ok=True)
DOCS.mkdir(exist_ok=True)

df = pd.read_csv(DATA / "sample_dataset.csv")

# Document the meaningful supervised target and clean missing values.
df = df.drop(columns=["synthetic"], errors="ignore")
df = df.loc[:, df.isnull().mean() <= 0.40]
for col in df.select_dtypes(include="number").columns:
    df[col] = df[col].fillna(df[col].median())
for col in df.select_dtypes(include=["object", "category"]).columns:
    if col != "market_demand":
        df[col] = df[col].fillna("Unknown")
df["competitive_pressure"] = df["competitor_strength"] * df["company_count"]
df["value_index"] = df["adoption_score"] + df["customer_satisfaction"] - df["price_index"]
df.to_csv(DATA / "cleaned_dataset.csv", index=False)

X = df.drop(columns=["market_demand"])
y = df["market_demand"]
numeric = X.select_dtypes(include="number").columns.tolist()
categorical = X.select_dtypes(include=["object", "category"]).columns.tolist()

numeric_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="median")),
    ("scaler", StandardScaler()),
])
categorical_transformer = Pipeline([
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore")),
])
preprocessor = ColumnTransformer([
    ("numeric", numeric_transformer, numeric),
    ("categorical", categorical_transformer, categorical),
])

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.25, random_state=42, stratify=y
)

baseline = Pipeline([
    ("preprocessor", preprocessor),
    ("model", LogisticRegression(max_iter=1000, random_state=42)),
])
baseline.fit(X_train, y_train)
baseline_pred = baseline.predict(X_test)
baseline_accuracy = accuracy_score(y_test, baseline_pred)

pd.DataFrame({
    "actual": y_test,
    "predicted": baseline_pred,
}).head(10).to_csv(MODELS / "linear_predictions.csv", index=False)

rf = Pipeline([
    ("preprocessor", preprocessor),
    ("model", RandomForestClassifier(n_estimators=100, random_state=42)),
])
rf.fit(X_train, y_train)
rf_pred = rf.predict(X_test)
rf_accuracy = accuracy_score(y_test, rf_pred)

tree = Pipeline([
    ("preprocessor", preprocessor),
    ("model", DecisionTreeClassifier(max_depth=5, random_state=42)),
])
tree.fit(X_train, y_train)
tree_pred = tree.predict(X_test)
tree_accuracy = accuracy_score(y_test, tree_pred)
rules = export_text(tree.named_steps["model"], feature_names=tree.named_steps["preprocessor"].get_feature_names_out())
(MODELS / "decision_tree_rules.txt").write_text(rules, encoding="utf-8")

plt.figure(figsize=(10, 6))
feature_names = tree.named_steps["preprocessor"].get_feature_names_out()
importances = tree.named_steps["model"].feature_importances_
order = np.argsort(importances)[-10:]
plt.barh(np.array(feature_names)[order], importances[order])
plt.title("Decision Tree Feature Importance")
plt.tight_layout()
plt.savefig(MODELS / "feature_importances.png")
plt.close()

scores = pd.DataFrame([
    {"model": "LogisticRegression", "metric": "accuracy", "score": baseline_accuracy},
    {"model": "RandomForestClassifier", "metric": "accuracy", "score": rf_accuracy},
    {"model": "DecisionTreeClassifier", "metric": "accuracy", "score": tree_accuracy},
])
scores.to_csv(MODELS / "results.csv", index=False)

scored = X_test.copy()
scored["actual_market_demand"] = y_test
scored["predicted_market_demand"] = rf_pred
scored.to_csv(DATA / "scored_records.csv", index=False)

best = rf if rf_accuracy >= max(baseline_accuracy, tree_accuracy) else (
    baseline if baseline_accuracy >= tree_accuracy else tree
)
joblib.dump(best, MODELS / "best_model.pkl")

cv_scores = cross_val_score(best, X, y, cv=min(5, y.value_counts().min()), scoring="accuracy")
cv_row = pd.DataFrame([{
    "model": "Best model cross-validation",
    "metric": "accuracy_mean",
    "score": cv_scores.mean(),
}])
scores = pd.concat([scores, cv_row], ignore_index=True)
scores.to_csv(MODELS / "results.csv", index=False)

train_sizes, train_scores, test_scores = learning_curve(
    best, X, y, cv=min(5, y.value_counts().min()), scoring="accuracy",
    train_sizes=np.linspace(0.2, 1.0, 5), random_state=42
)
plt.figure(figsize=(8, 5))
plt.plot(train_sizes, test_scores.mean(axis=1), marker="o", label="Cross-validation")
plt.plot(train_sizes, train_scores.mean(axis=1), marker="o", label="Training")
plt.xlabel("Training records")
plt.ylabel("Accuracy")
plt.title("Learning Curve")
plt.legend()
plt.tight_layout()
plt.savefig(MODELS / "learning_curve.png")
plt.close()

param_grid = {
    "model__n_estimators": [50, 100, 150, 200],
    "model__max_depth": [3, 5, 7, None],
    "model__min_samples_split": [2, 3, 4],
    "model__min_samples_leaf": [1, 2, 3],
}
tuner = RandomizedSearchCV(
    rf, param_grid, n_iter=20, cv=min(5, y.value_counts().min()),
    scoring="accuracy", random_state=42, n_jobs=-1
)
with warnings.catch_warnings():
    warnings.simplefilter("ignore")
    tuner.fit(X_train, y_train)
tuned_accuracy = accuracy_score(y_test, tuner.predict(X_test))
joblib.dump(tuner.best_estimator_, MODELS / "tuned_model.pkl")

joblib.dump(StandardScaler(), MODELS / "scaler.pkl")

(MODELS / "model_card.md").write_text(
    f"""# Model Card

## Intended Use
Demonstrate a small synthetic market-demand classifier. Not for real investment or market decisions.

## Target
`market_demand` (Low, Medium, High), based on synthetic market features.

## Models Compared
- Logistic Regression baseline
- Random Forest
- Decision Tree with depth 5

## Evaluation
The sample is too small for reliable real-world conclusions. The best test accuracy was {max(baseline_accuracy, rf_accuracy, tree_accuracy):.3f}.
The five-fold cross-validation mean was {cv_scores.mean():.3f} (standard deviation {cv_scores.std():.3f}).

## Tuned Model
Best parameters: `{tuner.best_params_}`
Tuned test accuracy: {tuned_accuracy:.3f}

## Limitations
Synthetic data, limited sample size, and class imbalance may reduce generalisation.
""",
    encoding="utf-8",
)

print("Baseline accuracy:", baseline_accuracy)
print("Random Forest accuracy:", rf_accuracy)
print("Decision Tree accuracy:", tree_accuracy)
print("Cross-validation mean:", cv_scores.mean(), "std:", cv_scores.std())
print("Best tuned parameters:", tuner.best_params_)
