import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score, mean_absolute_error, mean_squared_error
import pickle


#  Load Dataset

df = pd.read_csv("../data/AmesHousing.csv")
print("Dataset Loaded. Shape:", df.shape)


#  Feature Engineering

df["PropertyAge"] = df["Yr Sold"] - df["Year Built"]

# Remove raw year columns (avoid multicollinearity)
df.drop(columns=["Yr Sold", "Year Built"], inplace=True)


#  Select Final Features

selected_features = [
    "Neighborhood",
    "Gr Liv Area",
    "Lot Area",
    "Bedroom AbvGr",
    "Full Bath",
    "Overall Qual",
    "Functional",
    "Bsmt Qual",
    "Garage Cars",
    "Fireplaces",
    "Total Bsmt SF",
    "PropertyAge",
    "SalePrice"
]

df = df[selected_features]


# Handle Missing Values

df["Bsmt Qual"] = df["Bsmt Qual"].fillna("None")
df["Functional"] = df["Functional"].fillna("Typ")
df["Garage Cars"] = df["Garage Cars"].fillna(0)
df["Total Bsmt SF"] = df["Total Bsmt SF"].fillna(0)

# Drop any remaining missing values
df = df.dropna()

print("Missing values after cleaning:", df.isnull().sum().sum())


#  Baseline Model (Basic Features Only)

baseline_features = [
    "Gr Liv Area",
    "Bedroom AbvGr",
    "Full Bath"
]

X_base = df[baseline_features]
y_base = df["SalePrice"]

Xb_train, Xb_test, yb_train, yb_test = train_test_split(
    X_base, y_base, test_size=0.2, random_state=42
)

baseline_model = LinearRegression()
baseline_model.fit(Xb_train, yb_train)
baseline_preds = baseline_model.predict(Xb_test)

baseline_r2 = r2_score(yb_test, baseline_preds)
baseline_mae = mean_absolute_error(yb_test, baseline_preds)
baseline_rmse = np.sqrt(mean_squared_error(yb_test, baseline_preds))

print("\n🔴 Baseline Model Results:")
print("R2 Score:", baseline_r2)
print("MAE:", baseline_mae)
print("RMSE:", baseline_rmse)


#  Encode Categorical Features

df_encoded = pd.get_dummies(
    df,
    columns=["Neighborhood", "Bsmt Qual", "Functional"],
    drop_first=True
)


#  Prepare Final Dataset

X = df_encoded.drop("SalePrice", axis=1)
y = df_encoded["SalePrice"]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("\nTraining data shape:", X_train.shape)

#  Linear Regression

lr = LinearRegression()
lr.fit(X_train, y_train)
lr_preds = lr.predict(X_test)

# Cross Validation
lr_cv_scores = cross_val_score(
    LinearRegression(),
    X,
    y,
    cv=5,
    scoring='r2'
)

print("\n🔵 Linear Regression Cross-Validation R2 Scores:", lr_cv_scores)
print("Average CV R2:", lr_cv_scores.mean())

lr_r2 = r2_score(y_test, lr_preds)
lr_mae = mean_absolute_error(y_test, lr_preds)
lr_rmse = np.sqrt(mean_squared_error(y_test, lr_preds))

print("\n🔵 Linear Regression Results:")
print("R2 Score:", lr_r2)
print("MAE:", lr_mae)
print("RMSE:", lr_rmse)


#  Random Forest

rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_preds = rf.predict(X_test)

# Cross Validation
rf_cv_scores = cross_val_score(
    RandomForestRegressor(n_estimators=100, random_state=42),
    X,
    y,
    cv=5,
    scoring='r2'
)

print("\n🟢 Random Forest Cross-Validation R2 Scores:", rf_cv_scores)
print("Average CV R2:", rf_cv_scores.mean())

rf_r2 = r2_score(y_test, rf_preds)
rf_mae = mean_absolute_error(y_test, rf_preds)
rf_rmse = np.sqrt(mean_squared_error(y_test, rf_preds))

print("\n🟢 Random Forest Results:")
print("R2 Score:", rf_r2)
print("MAE:", rf_mae)
print("RMSE:", rf_rmse)


#  Select Best Model Based on CV

if rf_cv_scores.mean() > lr_cv_scores.mean():
    print("\n✅ Random Forest selected as final model (based on CV).")
    best_model = rf
else:
    print("\n✅ Linear Regression selected as final model (based on CV).")
    best_model = lr


#  Save Final Model

with open("model.pkl", "wb") as f:
    pickle.dump(best_model, f)

print("\n🎯Model saved successfully as model.pkl")
# Save feature column names
with open("columns.pkl", "wb") as f:
    pickle.dump(X.columns.tolist(), f)

print("Feature columns saved as columns.pkl")
import matplotlib.pyplot as plt
import os

# 📊 Use best model predictions for graph
if isinstance(best_model, RandomForestRegressor):
    y_pred = rf_preds
else:
    y_pred = lr_preds

# 📈 Actual vs Predicted Graph
plt.figure(figsize=(6,5))
plt.scatter(y_test, y_pred, alpha=0.6)
plt.xlabel("Actual Prices")
plt.ylabel("Predicted Prices")
plt.title("Actual vs Predicted House Prices")
plt.grid()

# Diagonal reference line
plt.plot([y_test.min(), y_test.max()],
         [y_test.min(), y_test.max()])

plt.tight_layout()

# Save graph
file_path = "actual_vs_predicted.png"
plt.savefig(file_path, dpi=300)
plt.close()

print(f"\n📊 Graph saved as {file_path}")

# Open automatically (Windows)
os.startfile(file_path)
import matplotlib.pyplot as plt
import os

models = ["Linear Regression", "Random Forest"]
scores = [lr_r2, rf_r2]

plt.figure(figsize=(6,5))
plt.bar(models, scores)
plt.xlabel("Models")
plt.ylabel("R2 Score")
plt.title("Model Comparison")
plt.grid()

plt.tight_layout()

file_path = "model_comparison.png"
plt.savefig(file_path, dpi=300)
plt.close()

print(f"\n📊 Model comparison graph saved as {file_path}")

os.startfile(file_path)
import pandas as pd

results = pd.DataFrame({
    "Actual Price": y_test,
    "Predicted Price": y_pred
})

results["Error"] = abs(results["Actual Price"] - results["Predicted Price"])

print(results.head(10))  # first 10 values